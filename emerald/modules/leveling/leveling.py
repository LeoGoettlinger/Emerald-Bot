import asyncio
import io
import logging
import math
import random
import re
from datetime import datetime, timezone
from typing import Optional, Union, List, Dict, Any, Tuple

import discord
from discord.ext import commands

from emerald.core import commands as emerald_commands
from emerald.core.config import Config
from emerald.core.utils.chat_formatting import (
    humanize_timedelta,
    pagify,
    inline,
    box,
)
from emerald.core.utils import AsyncIter
from emerald.core.utils.views import ConfirmView, ROCK_PAPER_SCISSORS_OPTIONS
from emerald.core.utils.chat_formatting import random_user_color

log = logging.getLogger("emerald.modules.leveling")


class Leveling(commands.Cog):
    """
    Leveling system inspired by MEE6, ProBot, Nova Bot, and GalaxyBot.
    
    Features:
    - XP earned from messages and voice chat
    - Level up notifications
    - Role rewards at specific levels
    - Leaderboards with various views
    - Level/rank cards
    - XP multipliers and cooldowns
    - Stacking role rewards
    """

    def __init__(self, bot: emerald_commands.Emerald):
        self.bot = bot
        self.config = Config.get_conf(self, 9837462, force_registration=True)
        self._messages_cache: Dict[int, List[Tuple[int, float]]] = {}
        self._voice_cache: Dict[int, Dict[int, float]] = {}
        self._levelup_locks: Dict[int, asyncio.Lock] = {}
        self._ready = False
        random.seed()
        
        self.config.register_guild(
            enabled=False,
            xp_per_message=15,
            xp_cooldown=60,
            voice_xp_per_minute=10,
            voice_xp_cooldown=60,
            level_up_channel=None,
            level_up_message="{user} has leveled up to level {level}!",
            level_up_dm=False,
            role_rewards={},
            stacking_rewards=False,
            xp_multiplier=1.0,
            voice_enabled=True,
            double_xp_roles=[],
            triple_xp_roles=[],
            hide_xp_roles=[],
        )
        
        self.config.init_custom("LEVELS", 2)
        self.config.register_custom("LEVELS", xp=0, level=0, last_message_time=0, last_voice_time=0)

    def initialize(self):
        self._ready = True
        self.bot.loop.create_task(self._background_xp_gather())

    # ============================================================
    # DATA
    # ============================================================

    async def _get_user_xp(self, user_id: int, guild_id: int) -> int:
        return await self.config.custom("LEVELS", str(user_id), str(guild_id)).xp()

    async def _get_user_level(self, user_id: int, guild_id: int) -> int:
        return await self.config.custom("LEVELS", str(user_id), str(guild_id)).level()

    async def _set_user_xp(self, user_id: int, guild_id: int, xp: int):
        await self.config.custom("LEVELS", str(user_id), str(guild_id)).xp.set(xp)

    async def _set_user_level(self, user_id: int, guild_id: int, level: int):
        await self.config.custom("LEVELS", str(user_id), str(guild_id)).level.set(level)

    async def _get_all_user_data(self) -> Dict[str, Dict[str, Dict[str, Any]]]:
        """Get all custom XP data. Returns {user_id: {guild_id: {xp, level, ...}}}."""
        return await self.config.custom("LEVELS").all()

    async def _get_guild_settings(self, guild_id: int) -> dict:
        return await self.config.guild_from_id(guild_id).all()

    @staticmethod
    def _calculate_level(xp: int) -> int:
        """Calculate level from XP. Level 0 = 0 XP, level N requires 5*N^2 + 50*N + 100 XP."""
        if xp < 100:
            return 0
        level = 0
        remaining = xp
        while remaining >= 100 + 5 * level * level + 50 * level:
            remaining -= 100 + 5 * level * level + 50 * level
            level += 1
        return level

    @staticmethod
    def _calculate_xp_for_level(level: int) -> int:
        """Calculate XP needed to reach a level."""
        total = 0
        for i in range(level):
            total += 100 + 5 * i * i + 50 * i
        return total

    @staticmethod
    def _xp_to_next_level(level: int, current_xp: int) -> int:
        """Calculate XP needed to reach next level."""
        next_level_xp = Leveling._calculate_xp_for_level(level + 1)
        total_xp_for_current = Leveling._calculate_xp_for_level(level)
        return next_level_xp - (current_xp - total_xp_for_current)

    async def _add_xp(self, user_id: int, guild_id: int, amount: float) -> Tuple[bool, int, int]:
        """Add XP to a user. Returns (leveled_up, old_level, new_level)."""
        current_xp = await self._get_user_xp(user_id, guild_id)
        current_level = await self._get_user_level(user_id, guild_id)
        new_xp = current_xp + int(amount)
        
        await self._set_user_xp(user_id, guild_id, new_xp)
        
        new_level = self._calculate_level(new_xp)
        if new_level > current_level:
            await self._set_user_level(user_id, guild_id, new_level)
            if new_level != current_level:
                await self._handle_levelup(user_id, guild_id, new_level)
            return True, current_level, new_level
        
        return False, current_level, current_level

    async def _handle_levelup(self, user_id: int, guild_id: int, new_level: int):
        """Handle level up event."""
        guild = self.bot.get_guild(guild_id)
        if not guild:
            return
        
        user = guild.get_member(user_id)
        if not user:
            try:
                user = await guild.fetch_member(user_id)
            except discord.HTTPException:
                return
        
        settings = await self._get_guild_settings(guild_id)
        
        # Apply role rewards
        role_rewards = settings.get("role_rewards", {})
        stacking = settings.get("stacking_rewards", False)
        
        rewards = []
        for level_str, role_id in sorted(role_rewards.items(), key=lambda x: int(x[0])):
            level_req = int(level_str)
            if level_req <= new_level:
                role = guild.get_role(role_id)
                if role:
                    rewards.append(role)
        
        if not stacking and rewards:
            # Remove previous level rewards
            for level_str, role_id in role_rewards.items():
                prev_role = guild.get_role(role_id)
                if prev_role and prev_role in user.roles:
                    await user.remove_roles(prev_role, reason="Leveling role reward")
        
        # Add new rewards
        for role in rewards:
            if role not in user.roles:
                await user.add_roles(role, reason=f"Leveling reward for level {new_level}")
        
        # Send level up message
        level_up_channel_id = settings.get("level_up_channel")
        if level_up_channel_id:
            channel = guild.get_channel(level_up_channel_id)
            if channel:
                message_template = settings.get("level_up_message", "{user} has leveled up to level {level}!")
                xp_for_current = self._calculate_xp_for_level(new_level)
                xp_for_next = self._xp_to_next_level(new_level, await self._get_user_xp(user_id, guild_id))
                
                formatted = message_template.format(
                    user=user.mention,
                    level=new_level,
                    xp_to_next=xp_for_next,
                    server=guild.name,
                )
                
                embed = discord.Embed(
                    title="🎉 Level Up!",
                    description=formatted,
                    color=user.top_role.color,
                )
                embed.add_field(name="Level", value=str(new_level), inline=True)
                embed.add_field(name="Total XP", value=str(await self._get_user_xp(user_id, guild_id)), inline=True)
                embed.add_field(name="XP to Next", value=f"{xp_for_next} XP", inline=True)
                embed.set_thumbnail(url=user.display_avatar.url)
                
                await channel.send(embed=embed)
        
        # DM level up message
        if settings.get("level_up_dm"):
            embed = discord.Embed(
                title="🎉 Level Up!",
                description=f"You've reached level **{new_level}** in **{guild.name}**!",
                color=user.top_role.color,
            )
            embed.add_field(name="Total XP", value=str(await self._get_user_xp(user_id, guild_id)))
            try:
                await user.send(embed=embed)
            except discord.HTTPException:
                pass
        
        # Broadcast level up via bot events if applicable
        self.bot.dispatch("level_up", member=user, old_level=new_level - 1, new_level=new_level)

    # ============================================================
    # XP GATHERING
    # ============================================================

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if not self._ready:
            return
        if message.author.bot:
            return
        if not message.guild:
            return
        
        settings = await self._get_guild_settings(message.guild.id)
        if not settings.get("enabled", False):
            return
        
        # Check hide xp roles
        hide_roles = settings.get("hide_xp_roles", [])
        if any(role_id in [r.id for r in message.author.roles] for role_id in hide_roles):
            return
        
        # Check cooldown
        current_time = time.time()
        cooldown = settings.get("xp_cooldown", 60)
        
        cache_key = (message.author.id, message.guild.id)
        if cache_key in self._messages_cache:
            last_messages = self._messages_cache[cache_key]
            if len(last_messages) > 0:
                last_time = last_messages[-1][1]
                if current_time - last_time < cooldown:
                    return
        
        # Calculate XP
        xp_per_message = settings.get("xp_per_message", 15)
        multiplier = settings.get("xp_multiplier", 1.0)
        
        # Check for double/triple XP roles
        user_roles = [r.id for r in message.author.roles]
        for role_id in settings.get("double_xp_roles", []):
            if role_id in user_roles:
                multiplier *= 2.0
        for role_id in settings.get("triple_xp_roles", []):
            if role_id in user_roles:
                multiplier *= 3.0
        
        xp_to_add = xp_per_message * multiplier
        
        # Random bonus 5% chance for 2x XP
        if random.random() < 0.05:
            xp_to_add *= 2
        
        await self._add_xp(message.author.id, message.guild.id, xp_to_add)
        
        # Update cache
        if cache_key not in self._messages_cache:
            self._messages_cache[cache_key] = []
        self._messages_cache[cache_key].append((message.id, current_time))
        if len(self._messages_cache[cache_key]) > 10:
            self._messages_cache[cache_key].pop(0)

    @commands.Cog.listener()
    async def on_voice_state_update(self, member: discord.Member, before: discord.VoiceState, after: discord.VoiceState):
        if not self._ready:
            return
        if member.bot:
            return
        if not member.guild:
            return
        
        settings = await self._get_guild_settings(member.guild.id)
        if not settings.get("enabled", False):
            return
        if not settings.get("voice_enabled", True):
            return
        
        # Track voice session start times
        cache_key = (member.id, member.guild.id)
        
        if before.channel is None and after.channel is not None:
            # Joined voice channel
            self._voice_cache[cache_key] = {
                'start_time': time.time(),
                'channel_id': after.channel.id,
            }
        elif before.channel is not None and after.channel is not None:
            # Moved channels - keep the same start time
            if cache_key in self._voice_cache:
                self._voice_cache[cache_key]['channel_id'] = after.channel.id
        elif before.channel is not None and after.channel is None:
            # Left voice channel
            if cache_key in self._voice_cache:
                session_data = self._voice_cache.pop(cache_key)
                time_spent = time.time() - session_data['start_time']
                minutes = time_spent / 60.0
                
                xp_per_minute = settings.get("voice_xp_per_minute", 10)
                total_voice_xp = minutes * xp_per_minute
                
                await self._add_xp(member.id, member.guild.id, total_voice_xp)

    async def _background_xp_gather(self):
        """Background task to periodically check voice channels and award XP."""
        while True:
            await asyncio.sleep(120)  # Check every 2 minutes
            if not self._ready:
                continue
            
            for cache_key, session_data in list(self._voice_cache.items()):
                member_id, guild_id = cache_key
                guild = self.bot.get_guild(guild_id)
                if not guild:
                    continue
                
                member = guild.get_member(member_id)
                if not member:
                    continue
                
                # Check if member is still in voice channel
                if member.voice and member.voice.channel:
                    elapsed = time.time() - session_data['start_time']
                    if elapsed >= session_data.get('last_award', 0) + 60:  # Award every minute
                        settings = await self._get_guild_settings(guild_id)
                        if settings.get("enabled", False) and settings.get("voice_enabled", True):
                            xp_per_minute = settings.get("voice_xp_per_minute", 10)
                            await self._add_xp(member_id, guild_id, xp_per_minute)
                            session_data['last_award'] = elapsed

    # ============================================================
    # COMMANDS
    # ============================================================

    @commands.hybrid_command(name="level", aliases=["rank"])
    async def level(self, ctx: commands.Context, user: discord.Member = None):
        """
        Shows the level and XP of a user or yourself.
        """
        user = user or ctx.author
        settings = await self._get_guild_settings(ctx.guild.id)
        if not settings.get("enabled", False):
            return await ctx.send("Leveling is not enabled on this server!")
        
        xp = await self._get_user_xp(user.id, ctx.guild.id)
        level = await self._get_user_level(user.id, ctx.guild.id)
        xp_for_current = self._calculate_xp_for_level(level)
        xp_for_next = self._calculate_xp_for_level(level + 1)
        xp_to_next = xp_for_next - xp
        
        total_xp_next = self._calculate_xp_for_level(level + 1) - self._calculate_xp_for_level(level)
        progress = (xp - xp_for_current) / total_xp_next if total_xp_next > 0 else 0
        progress = min(progress, 1.0)
        
        embed = discord.Embed(
            title=f"Level Card - {user.display_name}",
            color=user.top_role.color if user.top_role.color else discord.Color.green(),
        )
        embed.set_thumbnail(url=user.display_avatar.url)
        embed.add_field(name="Level", value=str(level), inline=True)
        embed.add_field(name="XP", value=f"{xp - xp_for_current:,.0f} / {total_xp_next:,.0f}", inline=True)
        embed.add_field(name="Total XP", value=f"{xp:,}", inline=True)
        
        progress_bar = self._create_progress_bar(progress, 20)
        embed.add_field(name="\u200b", value=f"{progress_bar}\n`{xp_to_next:,} XP to next level`", inline=False)
        
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="leaderboard", aliases=["top", "levels", "ranking"])
    async def leaderboard(self, ctx: commands.Context, limit: int = 10, *, type: str = "level"):
        """
        Shows the leaderboard for the server.
        
        Type can be: level, xp, or message_count.
        """
        settings = await self._get_guild_settings(ctx.guild.id)
        if not settings.get("enabled", False):
            return await ctx.send("Leveling is not enabled on this server!")
        
        type = type.lower()
        if type not in ("level", "xp", "message_count"):
            type = "level"
        
        # Get all users with XP data
        all_xp_data = await self._get_all_user_data()
        
        guild_users = []
        guild_id_str = str(ctx.guild.id)
        for user_id_str, guilds_data in all_xp_data.items():
            if guild_id_str in guilds_data:
                user_data = guilds_data[guild_id_str]
                if isinstance(user_data, dict) and user_data.get("xp", 0) > 0:
                    guild_users.append({
                        'user_id': int(user_id_str),
                        'level': user_data.get("level", 0),
                        'xp': user_data.get("xp", 0),
                    })
        
        if not guild_users:
            return await ctx.send("No XP data found for this server!")
        
        if type == "level" or type == "xp":
            guild_users.sort(key=lambda x: x['xp'], reverse=True)
        else:
            guild_users.sort(key=lambda x: x['level'], reverse=True)
        
        guild_users = guild_users[:limit]
        
        embed = discord.Embed(
            title=f"🏆 Leaderboard - {ctx.guild.name}",
            color=discord.Color.gold(),
        )
        
        medals = ["🥇", "🥈", "🥉"]
        leaderboard_text = []
        
        for i, user_data in enumerate(guild_users):
            user = ctx.bot.get_user(user_data['user_id'])
            if not user:
                try:
                    user = await ctx.bot.fetch_user(user_data['user_id'])
                except discord.HTTPException:
                    user = None
            
            user_name = user.display_name if user else f"Unknown#{user_data['user_id'] % 10000:04d}"
            prefix = f"{medals[i]} " if i < 3 else f"{i+1}. "
            
            if type in ("level", "xp"):
                leaderboard_text.append(
                    f"{prefix}{user_name} - **Lv.{user_data['level']}**  ({user_data['xp']:,} XP)"
                )
            else:
                leaderboard_text.append(
                    f"{prefix}{user_name} - Level {user_data['level']}"
                )
        
        embed.description = "\n".join(leaderboard_text)
        embed.set_footer(text=f"Showing top {len(guild_users)} | Requested by {ctx.author.display_name}")
        
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="levelstats")
    @commands.has_permissions(manage_guild=True)
    async def levelstats(self, ctx: commands.Context):
        """
        Shows statistics about the leveling system.
        """
        settings = await self._get_guild_settings(ctx.guild.id)
        if not settings.get("enabled", False):
            return await ctx.send("Leveling is not enabled on this server!")
        
        all_xp_data = await self._get_all_user_data()
        total_users = 0
        total_xp = 0
        max_level = 0
        level_5_users = []
        
        guild_id_str = str(ctx.guild.id)
        for user_id_str, guilds_data in all_xp_data.items():
            if guild_id_str in guilds_data:
                guild_data = guilds_data[guild_id_str]
                if isinstance(guild_data, dict):
                    xp = guild_data.get("xp", 0)
                    if xp > 0:
                        total_users += 1
                        total_xp += xp
                        level = guild_data.get("level", 0)
                        if level > max_level:
                            max_level = level
                        if level >= 5:
                            level_5_users.append(user_id_str)
        
        embed = discord.Embed(
            title="📊 Leveling Stats",
            color=discord.Color.blurple(),
        )
        embed.add_field(name="Total Users", value=str(total_users), inline=True)
        embed.add_field(name="Total XP", value=f"{total_xp:,}", inline=True)
        embed.add_field(name="Avg XP/User", value=f"{total_xp / max(total_users, 1):,.0f}", inline=True)
        embed.add_field(name="Highest Level", value=str(max_level), inline=True)
        embed.add_field(name="Users level 5+", value=str(len(level_5_users)), inline=True)
        embed.add_field(name="Status", value="✅ Active" if settings.get("enabled") else "❌ Disabled", inline=True)
        embed.add_field(name="XP per Message", value=str(settings.get("xp_per_message")), inline=True)
        embed.add_field(name="Voice XP/min", value=str(settings.get("voice_xp_per_minute")), inline=True)
        embed.add_field(name="Stacked Rewards", value="✅ Yes" if settings.get("stacking_rewards") else "❌ No", inline=True)
        
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="rankcard")
    async def rankcard(self, ctx: commands.Context, user: discord.Member = None):
        """
        Shows a fancy rank card image for a user.
        """
        user = user or ctx.author
        settings = await self._get_guild_settings(ctx.guild.id)
        if not settings.get("enabled", False):
            return await ctx.send("Leveling is not enabled on this server!")
        
        xp = await self._get_user_xp(user.id, ctx.guild.id)
        level = await self._get_user_level(user.id, ctx.guild.id)
        xp_for_current = self._calculate_xp_for_level(level)
        xp_for_next = self._calculate_xp_for_level(level + 1)
        total_xp_next = xp_for_next - xp_for_current
        progress = (xp - xp_for_current) / total_xp_next if total_xp_next > 0 else 0
        progress = min(progress, 1.0)
        
        # Generate rank card (placeholder for now - would use image manipulation)
        embed = discord.Embed(
            title=f"Rank Card - {user.display_name}",
            color=user.top_role.color if user.top_role.color else discord.Color.green(),
        )
        embed.set_thumbnail(url=user.display_avatar.url)
        embed.add_field(name="Level", value=str(level), inline=True)
        embed.add_field(name="Total XP", value=f"{xp:,}", inline=True)
        embed.add_field(name="Rank Position", value="#TODO", inline=True)
        embed.add_field(name="Progress", value=self._create_progress_bar(progress, 20), inline=False)
        
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="ranktop")
    async def ranktop(self, ctx: commands.Context, limit: int = 10):
        """Shows top users by XP."""
        await self.leaderboard(ctx, limit=limit, type="xp")

    @commands.hybrid_command(name="ranklevel")
    async def ranklevel(self, ctx: commands.Context, limit: int = 10):
        """Shows top users by level."""
        await self.leaderboard(ctx, limit=limit, type="level")

    @commands.hybrid_group(name="leveling", aliases=["lvl", "lvlconfig"])
    @commands.has_permissions(manage_guild=True)
    async def leveling_config(self, ctx: commands.Context):
        """Configuration commands for the leveling system."""
        if ctx.invoked_subcommand is None:
            await ctx.send_help(ctx.command)
            return

    @leveling_config.command(name="enable", aliases=["on"])
    async def leveling_enable(self, ctx: commands.Context):
        """Enable the leveling system."""
        await self.config.guild(ctx.guild).enabled.set(True)
        await ctx.send("✅ Leveling system enabled!")

    @leveling_config.command(name="disable", aliases=["off"])
    async def leveling_disable(self, ctx: commands.Context):
        """Disable the leveling system."""
        await self.config.guild(ctx.guild).enabled.set(False)
        await ctx.send("❌ Leveling system disabled!")

    @leveling_config.command(name="xppmessage")
    async def leveling_xppmessage(self, ctx: commands.Context, amount: int):
        """Set XP per message."""
        if amount < 0 or amount > 1000:
            return await ctx.send("XP amount must be between 0 and 1000!")
        await self.config.guild(ctx.guild).xp_per_message.set(amount)
        await ctx.send(f"✅ XP per message set to {amount}!")

    @leveling_config.command(name="xpcooldown")
    async def leveling_xpcooldown(self, ctx: commands.Context, seconds: int):
        """Set XP cooldown between messages."""
        if seconds < 0 or seconds > 3600:
            return await ctx.send("Cooldown must be between 0 and 3600 seconds!")
        await self.config.guild(ctx.guild).xp_cooldown.set(seconds)
        await ctx.send(f"✅ XP cooldown set to {seconds}s!")

    @leveling_config.command(name="voicexp")
    async def leveling_voicexp(self, ctx: commands.Context, amount: int):
        """Set XP per minute in voice chat."""
        if amount < 0 or amount > 1000:
            return await ctx.send("XP amount must be between 0 and 1000!")
        await self.config.guild(ctx.guild).voice_xp_per_minute.set(amount)
        await ctx.send(f"✅ Voice XP per minute set to {amount}!")

    @leveling_config.command(name="levelchannel")
    async def leveling_levelchannel(self, ctx: commands.Context, channel: discord.TextChannel):
        """Set the channel for level-up announcements."""
        await self.config.guild(ctx.guild).level_up_channel.set(channel.id)
        await ctx.send(f"✅ Level-up channel set to {channel.mention}!")

    @leveling_config.command(name="levelmessage")
    async def leveling_levelmessage(self, ctx: commands.Context, *, message: str):
        """Set the level-up message template.
        Use {user}, {level}, {xp_to_next}, {server} as variables.
        """
        await self.config.guild(ctx.guild).level_up_message.set(message)
        await ctx.send("✅ Level-up message set!")

    @leveling_config.command(name="levelnotify")
    async def leveling_levelnotify(self, ctx: commands.Context, mode: str = None):
        """Set level-up notification mode. Options: channel, dm, both, none."""
        modes = {
            "channel": {"level_up_channel": ctx.guild.system_channel.id if ctx.guild.system_channel else None, "level_up_dm": False},
            "dm": {"level_up_dm": True},
            "both": {"level_up_dm": True},
            "none": {"level_up_dm": False},
        }
        if mode is None or mode.lower() not in modes:
            return await ctx.send("Usage: `!leveling levelnotify channel|dm|both|none`")
        
        mode = mode.lower()
        if mode == "channel":
            await self.config.guild(ctx.guild).level_up_dm.set(False)
        elif mode == "dm":
            await self.config.guild(ctx.guild).level_up_dm.set(True)
        elif mode == "both":
            await self.config.guild(ctx.guild).level_up_dm.set(True)
        else:
            await self.config.guild(ctx.guild).level_up_dm.set(False)
        
        await ctx.send(f"✅ Level-up notifications set to **{mode}**!")

    @leveling_config.command(name="role_reward", aliases=["roleaward", "addreward"])
    async def leveling_role_reward(self, ctx: commands.Context, level: int, role: discord.Role):
        """Add a role reward for a specific level."""
        role_rewards = await self.config.guild(ctx.guild).role_rewards()
        role_rewards[str(level)] = role.id
        await self.config.guild(ctx.guild).role_rewards.set(role_rewards)
        await ctx.send(f"✅ Role reward added: Level {level} → {role.mention}!")

    @leveling_config.command(name="remove_reward", aliases=["removereward", "delreward"])
    async def leveling_remove_reward(self, ctx: commands.Context, level: int):
        """Remove a role reward for a specific level."""
        role_rewards = await self.config.guild(ctx.guild).role_rewards()
        if str(level) in role_rewards:
            del role_rewards[str(level)]
            await self.config.guild(ctx.guild).role_rewards.set(role_rewards)
            await ctx.send(f"✅ Role reward for level {level} removed!")
        else:
            await ctx.send(f"No role reward found for level {level}!")

    @leveling_config.command(name="rewards", aliases=["list"])
    async def leveling_rewards(self, ctx: commands.Context):
        """List all role rewards."""
        role_rewards = await self.config.guild(ctx.guild).role_rewards()
        if not role_rewards:
            return await ctx.send("No role rewards configured!")
        
        embed = discord.Embed(
            title="🏆 Role Rewards",
            color=discord.Color.gold(),
        )
        
        for level_str in sorted(role_rewards.keys(), key=int):
            role_id = role_rewards[level_str]
            role = ctx.guild.get_role(role_id)
            role_name = role.name if role else f"Unknown Role ({role_id})"
            embed.add_field(name=f"Level {level_str}", value=role_name, inline=False)
        
        await ctx.send(embed=embed)

    @leveling_config.command(name="stacking")
    async def leveling_stacking(self, ctx: commands.Context, mode: str = None):
        """Enable/disable stacking role rewards (old rewards are kept when leveling up)."""
        if mode is None:
            current = await self.config.guild(ctx.guild).stacking_rewards()
            return await ctx.send(f"Stacking rewards is currently **{'enabled' if current else 'disabled'}**.")
        
        mode = mode.lower()
        if mode in ("on", "true", "enable", "enabled"):
            await self.config.guild(ctx.guild).stacking_rewards.set(True)
            await ctx.send("✅ Stacking rewards enabled!")
        elif mode in ("off", "false", "disable", "disabled"):
            await self.config.guild(ctx.guild).stacking_rewards.set(False)
            await ctx.send("✅ Stacking rewards disabled!")
        else:
            await ctx.send("Usage: `!leveling stacking on|off`")

    @leveling_config.command(name="multiplier")
    async def leveling_multiplier(self, ctx: commands.Context, multiplier: float):
        """Set a global XP multiplier for the server."""
        if multiplier < 0.1 or multiplier > 10.0:
            return await ctx.send("Multiplier must be between 0.1 and 10.0!")
        await self.config.guild(ctx.guild).xp_multiplier.set(multiplier)
        await ctx.send(f"✅ XP multiplier set to {multiplier}x!")

    @leveling_config.command(name="doublexp")
    async def leveling_doublexp(self, ctx: commands.Context, role: discord.Role, mode: str = "add"):
        """Add/remove a role that gets double XP."""
        double_roles = await self.config.guild(ctx.guild).double_xp_roles()
        if mode.lower() in ("add", "on"):
            if role.id not in double_roles:
                double_roles.append(role.id)
            await self.config.guild(ctx.guild).double_xp_roles.set(double_roles)
            await ctx.send(f"✅ {role.mention} now gets **2x XP**!")
        elif mode.lower() in ("remove", "off"):
            if role.id in double_roles:
                double_roles.remove(role.id)
            await self.config.guild(ctx.guild).double_xp_roles.set(double_roles)
            await ctx.send(f"❌ Removed 2x XP from {role.mention}!")

    @leveling_config.command(name="triplexp")
    async def leveling_triplexp(self, ctx: commands.Context, role: discord.Role, mode: str = "add"):
        """Add/remove a role that gets triple XP."""
        triple_roles = await self.config.guild(ctx.guild).triple_xp_roles()
        if mode.lower() in ("add", "on"):
            if role.id not in triple_roles:
                triple_roles.append(role.id)
            await self.config.guild(ctx.guild).triple_xp_roles.set(triple_roles)
            await ctx.send(f"✅ {role.mention} now gets **3x XP**!")
        elif mode.lower() in ("remove", "off"):
            if role.id in triple_roles:
                triple_roles.remove(role.id)
            await self.config.guild(ctx.ctx.guild).triple_xp_roles.set(triple_roles)
            await ctx.send(f"❌ Removed 3x XP from {role.mention}!")

    @leveling_config.command(name="hiderole", aliases=["hide"])
    async def leveling_hiderole(self, ctx: commands.Context, role: discord.Role, mode: str = "add"):
        """Add/remove a role that doesn't gain XP."""
        hide_roles = await self.config.guild(ctx.guild).hide_xp_roles()
        if mode.lower() in ("add", "on"):
            if role.id not in hide_roles:
                hide_roles.append(role.id)
            await self.config.guild(ctx.guild).hide_xp_roles.set(hide_roles)
            await ctx.send(f"✅ {role.mention} will not gain XP!")
        elif mode.lower() in ("remove", "off"):
            if role.id in hide_roles:
                hide_roles.remove(role.id)
            await self.config.guild(ctx.guild).hide_xp_roles.set(hide_roles)
            await ctx.send(f"❌ {role.mention} can now gain XP!")

    @leveling_config.command(name="voice")
    async def leveling_voice(self, ctx: commands.Context, mode: str = None):
        """Enable/disable voice channel XP."""
        if mode is None:
            current = await self.config.guild(ctx.guild).voice_enabled()
            return await ctx.send(f"Voice XP is currently **{'enabled' if current else 'disabled'}**.")
        
        mode = mode.lower()
        if mode in ("on", "true", "enable", "enabled"):
            await self.config.guild(ctx.guild).voice_enabled.set(True)
            await ctx.send("✅ Voice XP enabled!")
        elif mode in ("off", "false", "disable", "disabled"):
            await self.config.guild(ctx.guild).voice_enabled.set(False)
            await ctx.send("✅ Voice XP disabled!")
        else:
            await ctx.send("Usage: `!leveling voice on|off`")

    @leveling_config.command(name="reset")
    async def leveling_reset(self, ctx: commands.Context, confirmation: str = None):
        """Reset all leveling data for this server."""
        if not confirmation or confirmation.lower() != "confirm":
            return await ctx.send("⚠️ This will delete ALL leveling data for this server. Type `!leveling reset confirm` to continue.")
        
        all_xp_data = await self._get_all_user_data()
        guild_id_str = str(ctx.guild.id)
        for user_id_str, guilds_data in all_xp_data.items():
            try:
                if guild_id_str in guilds_data:
                    await self.config.custom("LEVELS", user_id_str, guild_id_str).clear()
            except Exception:
                pass
        
        await ctx.send("✅ All leveling data has been reset for this server!")

    @leveling_config.command(name="setuser")
    @commands.has_permissions(manage_guild=True)
    async def leveling_setuser(self, ctx: commands.Context, user: discord.Member, level: int = None, xp: int = None):
        """Set a user's level and/or XP."""
        if level is not None:
            await self.config.custom("LEVELS", str(user.id), str(ctx.guild.id)).level.set(level)
        if xp is not None:
            await self.config.custom("LEVELS", str(user.id), str(ctx.guild.id)).xp.set(xp)
        
        if level is not None and xp is not None:
            await ctx.send(f"✅ {user.mention} set to level {level} with {xp} XP!")
        elif level is not None:
            # Calculate XP for the given level
            total_xp = self._calculate_xp_for_level(level + 1) - 1
            await self.config.custom("LEVELS", str(user.id), str(ctx.guild.id)).xp.set(total_xp)
            await ctx.send(f"✅ {user.mention} set to level {level}!")
        elif xp is not None:
            level = self._calculate_level(xp)
            await self.config.custom("LEVELS", str(user.id), str(ctx.guild.id)).level.set(level)
            await ctx.send(f"✅ {user.mention} set to {xp} XP (level {level})!")

    @leveling_config.command(name="resetuser")
    @commands.has_permissions(manage_guild=True)
    async def leveling_resetuser(self, ctx: commands.Context, user: discord.Member):
        """Reset a user's leveling data."""
        await self.config.custom("LEVELS", str(user.id), str(ctx.guild.id)).set_raw("xp", value=0)
        await self.config.custom("LEVELS", str(user.id), str(ctx.guild.id)).set_raw("level", value=0)
        await self.config.custom("LEVELS", str(user.id), str(ctx.guild.id)).set_raw("last_message_time", value=0)
        await self.config.custom("LEVELS", str(user.id), str(ctx.guild.id)).set_raw("last_voice_time", value=0)
        await ctx.send(f"✅ {user.mention}'s leveling data has been reset!")

    @leveling_config.command(name="settings", aliases=["config", "show"])
    async def leveling_settings(self, ctx: commands.Context):
        """Show current leveling settings."""
        settings = await self._get_guild_settings(ctx.guild.id)
        
        embed = discord.Embed(
            title="⚙️ Leveling Settings",
            color=discord.Color.dark_green(),
        )
        embed.add_field(name="Enabled", value="✅ Yes" if settings.get("enabled") else "❌ No", inline=True)
        embed.add_field(name="XP per Message", value=settings.get("xp_per_message"), inline=True)
        embed.add_field(name="XP Cooldown", value=f"{settings.get('xp_cooldown')}s", inline=True)
        embed.add_field(name="Voice XP/min", value=settings.get("voice_xp_per_minute"), inline=True)
        embed.add_field(name="Voice Enabled", value="✅" if settings.get("voice_enabled") else "❌", inline=True)
        embed.add_field(name="Multipler", value=f"{settings.get('xp_multiplier')}x", inline=True)
        embed.add_field(name="Stacking Rewards", value="✅" if settings.get("stacking_rewards") else "❌", inline=True)
        
        role_rewards = settings.get("role_rewards", {})
        if role_rewards:
            rewards_text = "\n".join(
                f"Level {level}: <@&{role_id}>" for level, role_id in sorted(role_rewards.items(), key=lambda x: int(x[0]))
            )
        else:
            rewards_text = "No rewards configured"
        
        embed.add_field(name="Role Rewards", value=rewards_text, inline=False)
        
        double_roles = settings.get("double_xp_roles", [])
        if double_roles:
            embed.add_field(name="2x XP Roles", value=" ".join(f"<@&{r}>" for r in double_roles), inline=False)
        
        triple_roles = settings.get("triple_xp_roles", [])
        if triple_roles:
            embed.add_field(name="3x XP Roles", value=" ".join(f"<@&{r}>" for r in triple_roles), inline=False)
        
        await ctx.send(embed=embed)

    # ============================================================
    # HELPERS
    # ============================================================

    @staticmethod
    def _create_progress_bar(progress: float, length: int) -> str:
        """Create a text-based progress bar."""
        filled = int(progress * length)
        bar = "█" * filled + "░" * (length - filled)
        return f"`{bar}`"


# Import time at the top
import time


def main():
    pass


# For bot startup
Leveling.initialize = Leveling.initialize.__get__(Leveling)
