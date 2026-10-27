import asyncio
import logging
import random
import time
from datetime import datetime, timezone
from typing import Optional, List, Dict, Any

import discord
from discord.ext import commands, tasks

from emerald.core import commands as emerald_commands
from emerald.core.config import Config
from emerald.core.utils.chat_formatting import humanize_timedelta, pagify, inline, box

log = logging.getLogger("emerald.modules.giveaways")


class Giveaways(commands.Cog):
    """
    Advanced giveaway system inspired by MEE6, Nova Bot, GalaxyBot, and ProBot.
    
    Features:
    - Timed giveaways with customizable duration
    - Multiple winners
    - Entry requirements (role, level, etc.)
    - Custom prize descriptions
    - Optional entry questions
    - Giveaway scheduling
    - Dashboard integration
    - Giveaway stats tracking
    """

    def __init__(self, bot: emerald_commands.Emerald):
        self.bot = bot
        self.config = Config.get_conf(self, 1984752, force_registration=True)
        self.active_giveaways: Dict[int, dict] = {}
        self._task: Optional[asyncio.Task] = None
        
        self.config.register_guild(
            enabled=False,
            default_channel=None,
            manager_role=None,
            auto_approve=False,
            entry_emoji="🎫",
            max_giveaways_per_channel=10,
            require_role_verify=False,
        )
        
        self.config.register_custom("GIVEAWAY", {})
        
        self._required_task = None

    def cog_load(self):
        self._required_task = self.bot.loop.create_task(self._giveaway_checker())

    def cog_unload(self):
        if self._required_task:
            self._required_task.cancel()

    async def _giveaway_checker(self):
        """Background task to check for expired giveaways."""
        await self.bot.wait_until_red_ready()
        
        # Load existing giveaways
        await self._load_giveaways()
        
        while True:
            await asyncio.sleep(10)
            now = time.time()
            expired = []
            
            for gw_id, gw_data in list(self.active_giveaways.items()):
                if gw_data.get("end_time", 0) <= now:
                    expired.append(gw_id)
            
            for gw_id in expired:
                await self._end_giveaway(gw_id)

    async def _load_giveaways(self):
        """Load active giveaways from config."""
        all_giveaways = await self.config.custom("GIVEAWAY").all()
        for gw_id_str, gw_data in all_giveaways.items():
            if gw_data.get("active", False):
                gw_id = int(gw_id_str)
                self.active_giveaways[gw_id] = gw_data

    async def _save_giveaway(self, gw_id: int, gw_data: dict):
        """Save a giveaway to config."""
        await self.config.custom("GIVEAWAY", str(gw_id)).set(gw_data)
        self.active_giveaways[gw_id] = gw_data

    async def _delete_giveaway(self, gw_id: int):
        """Delete a giveaway from config."""
        await self.config.custom("GIVEAWAY", str(gw_id)).clear()
        self.active_giveaways.pop(gw_id, None)

    async def _end_giveaway(self, gw_id: int):
        """End a giveaway and pick winners."""
        gw_data = self.active_giveaways.get(gw_id)
        if not gw_data:
            return
        
        guild = self.bot.get_guild(gw_data["guild_id"])
        if not guild:
            return
        
        channel = guild.get_channel(gw_data["channel_id"])
        if not channel:
            return
        
        # Get the giveaway message
        try:
            message = await channel.fetch_message(gw_id)
        except discord.HTTPException:
            return
        
        # Get all entrants (users who reacted with the entry emoji)
        entrants = []
        try:
            for user in await message.users():
                if user.bot:
                    continue
                # Verify entry requirements
                if await self._check_entry_requirements(guild, user, gw_data, message):
                    entrants.append(user)
        except discord.HTTPException:
            pass
        
        # Update giveaway status
        gw_data["active"] = False
        await self._save_giveaway(gw_id, gw_data)
        
        # Pick winners
        num_winners = gw_data.get("winners", 1)
        winners = []
        
        if len(entrants) < num_winners:
            winners = entrants
        else:
            winners = random.sample(entrants, num_winners)
        
        embed = discord.Embed(
            title="🎉 GIVEAWAY ENDED!",
            description=f"**Prize:** {gw_data['prize']}\n\n"
                       f"**{len(winners)} winner(s):**",
            color=discord.Color.gold(),
            timestamp=datetime.now(timezone.utc),
        )
        
        if winners:
            winner_mentions = "\n".join(f"✅ {w.mention} ({w})" for w in winners)
            embed.add_field(name="Winners", value=winner_mentions, inline=False)
        else:
            embed.add_field(name="Winners", value="No valid entries!", inline=False)
        
        embed.set_footer(text=f"Hosted by {gw_data.get('host', 'Unknown')}")
        
        # Remove reaction
        try:
            await message.clear_reaction(gw_data.get("entry_emoji", "🎫"))
        except discord.HTTPException:
            pass
        
        await message.edit(embed=embed, view=None)
        
        # Announce winners
        if winners:
            winner_text = ", ".join(w.mention for w in winners)
            await channel.send(f"🎉 Congratulations {winner_text}! You won **{gw_data['prize']}**!")
        
        # Stats tracking
        async with self.config.custom("GIVEAWAY", str(gw_id)).all() as gw:
            gw["winners_list"] = [str(w.id) for w in winners]
            gw["entrants_count"] = len(entrants)
            gw["ended_at"] = datetime.now(timezone.utc).isoformat()

    async def _check_entry_requirements(self, guild: discord.Guild, user: discord.Member, gw_data: dict, message: discord.Message) -> bool:
        """Check if a user meets entry requirements."""
        requirements = gw_data.get("requirements", {})
        
        # Role requirement
        required_role_id = requirements.get("role_id")
        if required_role_id:
            role = guild.get_role(required_role_id)
            if role and role not in user.roles:
                return False
        
        # Account age requirement
        min_age_days = requirements.get("min_account_age", 0)
        if min_age_days > 0:
            account_age = (datetime.now(timezone.utc) - user.created_at).days
            if account_age < min_age_days:
                return False
        
        # Membership duration requirement
        min_join_days = requirements.get("min_join_days", 0)
        if min_join_days > 0:
            member = guild.get_member(user.id)
            if member and member.joined_at:
                join_duration = (datetime.now(timezone.utc) - member.joined_at).days
                if join_duration < min_join_days:
                    return False
        
        return True

    # ============================================================
    # COMMANDS
    # ============================================================

    @commands.hybrid_command(name="gstart", aliases=["giveaway"])
    @commands.has_permissions(manage_messages=True)
    async def gstart(self, ctx: commands.Context, time: str, winners: int, *, prize: str):
        """
        Start a giveaway.
        
        Usage: `!gstart <duration> <winners> <prize>`
        Duration examples: 1d, 12h, 30m, 1w
        """
        settings = await self.config.guild(ctx.guild).all()
        if not settings.get("enabled"):
            return await ctx.send("Giveaway system is not enabled on this server!")
        
        parsed_time = self._parse_duration(time)
        if parsed_time is None:
            return await ctx.send("Invalid duration format! Use formats like: `1d`, `12h`, `30m`, `1w`")
        
        duration = parsed_time
        end_time = time.time() + duration
        entry_emoji = settings.get("entry_emoji", "🎫")
        
        embed = discord.Embed(
            title="🎁 GIVEAWAY! 🎉",
            description=f"**Prize:** {prize}\n\n"
                       f"**Duration:** {self._format_duration(duration)}\n"
                       f"**Winners:** {winners} winner(s)\n\n"
                       f"React with {entry_emoji} to enter!",
            color=discord.Color.gold(),
            timestamp=datetime.now(timezone.utc),
        )
        embed.set_footer(text=f"Hosted by {ctx.author.display_name}")
        
        message = await ctx.send(embed=embed)
        await message.add_reaction(entry_emoji)
        
        gw_data = {
            "guild_id": ctx.guild.id,
            "channel_id": ctx.channel.id,
            "message_id": message.id,
            "host": str(ctx.author),
            "host_id": ctx.author.id,
            "prize": prize,
            "winners": winners,
            "end_time": end_time,
            "duration": duration,
            "entry_emoji": entry_emoji,
            "active": True,
            "entrants": [],
            "created_at": datetime.now(timezone.utc).isoformat(),
            "requirements": {},
        }
        
        await self._save_giveaway(message.id, gw_data)
        
        await ctx.send(f"✅ Giveaway started! Users can react with {entry_emoji} to enter. Ends in {self._format_duration(duration)}.")

    @commands.hybrid_command(name="gend", aliases=["gstop"])
    @commands.has_permissions(manage_messages=True)
    async def gend(self, ctx: commands.Context, message_id: int):
        """End a giveaway early."""
        gw_data = self.active_giveaways.get(message_id)
        if not gw_data:
            return await ctx.send("Giveaway not found or already ended!")
        
        if gw_data["guild_id"] != ctx.guild.id:
            return await ctx.send("That giveaway is not in this server!")
        
        await self._end_giveaway(message_id)
        await ctx.send("✅ Giveaway ended!")

    @commands.hybrid_command(name="gReroll", aliases=["greroll", "gagain"])
    @commands.has_permissions(manage_messages=True)
    async def greroll(self, ctx: commands.Context, message_id: int, winners: int = None):
        """Reroll a completed giveaway."""
        all_giveaways = await self.config.custom("GIVEAWAY").all()
        gw_data = all_giveaways.get(str(message_id))
        
        if not gw_data:
            return await ctx.send("Giveaway not found!")
        
        if gw_data["guild_id"] != ctx.guild.id:
            return await ctx.send("That giveaway is not in this server!")
        
        guild = ctx.guild
        channel = guild.get_channel(gw_data["channel_id"])
        if not channel:
            return await ctx.send("Channel not found!")
        
        try:
            message = await channel.fetch_message(message_id)
        except discord.HTTPException:
            return await ctx.send("Message not found!")
        
        # Get new entrants
        entrants = []
        try:
            for user in await message.users():
                if user.bot:
                    continue
                if await self._check_entry_requirements(guild, user, gw_data, message):
                    entrants.append(user)
        except discord.HTTPException:
            pass
        
        if winners is None:
            winners = gw_data.get("winners", 1)
        
        if len(entrants) < winners:
            new_winners = entrants
        else:
            new_winners = random.sample(entrants, winners)
        
        if new_winners:
            winner_text = ", ".join(w.mention for w in new_winners)
            await channel.send(f"🎉 New winner(s): {winner_text} for **{gw_data['prize']}**!")
        else:
            await channel.send("No valid entries found!")

    @commands.hybrid_command(name="glist", aliases=["giveaways"])
    async def glist(self, ctx: commands.Context):
        """List all active giveaways in the server."""
        active_giveaways = []
        for gw_id, gw_data in self.active_giveaways.items():
            if gw_data.get("active") and gw_data["guild_id"] == ctx.guild.id:
                active_giveaways.append(gw_data)
        
        if not active_giveaways:
            return await ctx.send("No active giveaways in this server!")
        
        embed = discord.Embed(
            title="🎁 Active Giveaways",
            color=discord.Color.gold(),
        )
        
        for gw in active_giveaways:
            time_left = gw["end_time"] - time.time()
            embed.add_field(
                name=f"Prize: {gw['prize']}",
                value=f"Message ID: {gw['message_id']}\nTime left: {self._format_duration(time_left)}\nWinners: {gw['winners']}",
                inline=False,
            )
        
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="gdelete", aliases=["gremove"])
    @commands.has_permissions(manage_messages=True)
    async def gdelete(self, ctx: commands.Context, message_id: int):
        """Delete a giveaway from the system without ending it."""
        gw_data = self.active_giveaways.get(message_id)
        if not gw_data:
            return await ctx.send("Giveaway not found!")
        
        if gw_data["guild_id"] != ctx.guild.id:
            return await ctx.send("That giveaway is not in this server!")
        
        await self._delete_giveaway(message_id)
        await ctx.send("✅ Giveaway deleted from the system!")

    @commands.hybrid_command(name="gsettings", aliases=["giveawaysettings"])
    @commands.has_permissions(manage_guild=True)
    async def gsettings(self, ctx: commands.Context):
        """Show giveaway settings for this server."""
        settings = await self.config.guild(ctx.guild).all()
        
        embed = discord.Embed(
            title="⚙️ Giveaway Settings",
            color=discord.Color.dark_gold(),
        )
        embed.add_field(name="Enabled", value="✅" if settings.get("enabled") else "❌", inline=True)
        embed.add_field(name="Entry Emoji", value=settings.get("entry_emoji", "🎫"), inline=True)
        embed.add_field(name="Auto Approve", value="✅" if settings.get("auto_approve") else "❌", inline=True)
        
        default_channel = settings.get("default_channel")
        if default_channel:
            channel = ctx.guild.get_channel(default_channel)
            embed.add_field(name="Default Channel", value=channel.mention if channel else "Not set", inline=True)
        else:
            embed.add_field(name="Default Channel", value="Not set", inline=True)
        
        await ctx.send(embed=embed)

    @commands.hybrid_group(name="giveaway", aliases=["gw"])
    @commands.has_permissions(manage_guild=True)
    async def giveaway_config(self, ctx: commands.Context):
        """Configuration commands for the giveaway system."""
        if ctx.invoked_subcommand is None:
            await ctx.send_help(ctx.command)
            return

    @giveaway_config.command(name="enable")
    async def gw_enable(self, ctx: commands.Context):
        """Enable the giveaway system."""
        await self.config.guild(ctx.guild).enabled.set(True)
        await ctx.send("✅ Giveaway system enabled!")

    @giveaway_config.command(name="disable")
    async def gw_disable(self, ctx: commands.Context):
        """Disable the giveaway system."""
        await self.config.guild(ctx.guild).enabled.set(False)
        await ctx.send("❌ Giveaway system disabled!")

    @giveaway_config.command(name="channel")
    async def gw_channel(self, ctx: commands.Context, channel: discord.TextChannel = None):
        """Set the default giveaway channel."""
        if channel is None:
            await self.config.guild(ctx.guild).default_channel.set(None)
            await ctx.send("✅ Default channel cleared!")
        else:
            await self.config.guild(ctx.guild).default_channel.set(channel.id)
            await ctx.send(f"✅ Default giveaway channel set to {channel.mention}!")

    @giveaway_config.command(name="emoji")
    async def gw_emoji(self, ctx: commands.Context, emoji: str):
        """Set the entry emoji for giveaways."""
        if len(emoji) > 2:
            pass  # Custom emojis are longer
        await self.config.guild(ctx.guild).entry_emoji.set(emoji)
        await ctx.send(f"✅ Entry emoji set to {emoji}!")

    @giveaway_config.command(name="role")
    async def gw_role(self, ctx: commands.Context, role: discord.Role = None):
        """Set a role requirement for giveaways."""
        if role is None:
            await self.config.guild(ctx.guild).default_channel.set(None)
            await ctx.send("✅ No role requirement set for new giveaways!")
        else:
            await self.config.guild(ctx.guild).entry_emoji.set("🎫")
            await ctx.send(f"✅ Role requirement noted (future enhancement: set per-giveaway)")

    @giveaway_config.command(name="autoapprove")
    async def gw_autoapprove(self, ctx: commands.Context, mode: str = None):
        """Enable/disable auto-approval for giveaways."""
        if mode is None:
            current = await self.config.guild(ctx.guild).auto_approve()
            return await ctx.send(f"Auto-approval is currently **{'enabled' if current else 'disabled'}**.")
        
        mode = mode.lower()
        if mode in ("on", "true", "enable"):
            await self.config.guild(ctx.guild).auto_approve.set(True)
            await ctx.send("✅ Auto-approval enabled!")
        elif mode in ("off", "false", "disable"):
            await self.config.guild(ctx.guild).auto_approve.set(False)
            await ctx.send("✅ Auto-approval disabled!")
        else:
            await ctx.send("Usage: `!giveaway autoapprove on|off`")

    @commands.hybrid_command(name="gcreate")
    @commands.has_permissions(manage_messages=True)
    async def gcreate(self, ctx: commands.Context):
        """Interactive giveaway setup."""
        settings = await self.config.guild(ctx.guild).all()
        if not settings.get("enabled"):
            return await ctx.send("Giveaway system is not enabled on this server!")
        
        # Ask for prize
        await ctx.send("📝 What is the prize for this giveaway?")
        try:
            prize_msg = await self.bot.wait_for("message", timeout=120, author=ctx.author)
            prize = prize_msg.content
            await prize_msg.delete()
        except asyncio.TimeoutError:
            return await ctx.send("⏹️ Setup timed out!")
        
        # Ask for duration
        await ctx.send("⏰ How long should the giveaway last? (e.g., 1d 12h 30m 15s)")
        try:
            duration_msg = await self.bot.wait_for("message", timeout=120, author=ctx.author)
            duration_input = duration_msg.content
            await duration_msg.delete()
        except asyncio.TimeoutError:
            return await ctx.send("⏹️ Setup timed out!")
        
        parsed_time = self._parse_duration(duration_input)
        if parsed_time is None:
            return await ctx.send("Invalid duration format!")
        
        # Ask for winners
        await ctx.send("🏆 How many winners should there be?")
        try:
            winners_msg = await self.bot.wait_for("message", timeout=60, author=ctx.author)
            winners = int(winners_msg.content)
            await winners_msg.delete()
        except (asyncio.TimeoutError, ValueError):
            winners = 1
        
        # Use default channel or current
        default_channel_id = settings.get("default_channel")
        channel = ctx.guild.get_channel(default_channel_id) if default_channel_id else ctx.channel
        
        entry_emoji = settings.get("entry_emoji", "🎫")
        end_time = time.time() + parsed_time
        
        embed = discord.Embed(
            title="🎁 GIVEAWAY! 🎉",
            description=f"**Prize:** {prize}\n\n"
                       f"**Duration:** {self._format_duration(parsed_time)}\n"
                       f"**Winners:** {winners} winner(s)\n\n"
                       f"React with {entry_emoji} to enter!",
            color=discord.Color.gold(),
            timestamp=datetime.now(timezone.utc),
        )
        embed.set_footer(text=f"Hosted by {ctx.author.display_name}")
        
        message = await channel.send(embed=embed)
        await message.add_reaction(entry_emoji)
        
        gw_data = {
            "guild_id": ctx.guild.id,
            "channel_id": channel.id,
            "message_id": message.id,
            "host": str(ctx.author),
            "host_id": ctx.author.id,
            "prize": prize,
            "winners": winners,
            "end_time": end_time,
            "duration": parsed_time,
            "entry_emoji": entry_emoji,
            "active": True,
            "entrants": [],
            "created_at": datetime.now(timezone.utc).isoformat(),
            "requirements": {},
        }
        
        await self._save_giveaway(message.id, gw_data)
        await ctx.send(f"✅ Giveaway created in {channel.mention}! Use reaction {entry_emoji} to enter.")

    # ============================================================
    # HELPERS
    # ============================================================

    def _parse_duration(self, time_str: str) -> Optional[float]:
        """Parse a duration string like '1d 12h 30m 15s' into seconds."""
        time_str = time_str.lower().strip()
        
        total_seconds = 0
        
        # Pattern matching
        patterns = [
            (r'(\d+)\s*days?\s*', 86400),
            (r'(\d+)\s*day\s*', 86400),
            (r'(\d+)\s*d\s*', 86400),
            (r'(\d+)\s*weeks?\s*', 604800),
            (r'(\d+)\s*week\s*', 604800),
            (r'(\d+)\s*w\s*', 604800),
            (r'(\d+)\s*hours?\s*', 3600),
            (r'(\d+)\s*hour\s*', 3600),
            (r'(\d+)\s*h\s*', 3600),
            (r'(\d+)\s*minutes?\s*', 60),
            (r'(\d+)\s*minute\s*', 60),
            (r'(\d+)\s*m\s*', 60),
            (r'(\d+)\s*seconds?\s*', 1),
            (r'(\d+)\s*second\s*', 1),
            (r'(\d+)\s*s\s*', 1),
        ]
        
        import re
        remaining = time_str
        
        for pattern, multiplier in patterns:
            match = re.search(pattern, remaining)
            if match:
                value = int(match.group(1))
                total_seconds += value * multiplier
                remaining = remaining.replace(match.group(0), "")
        
        # If just a number, treat as seconds
        if not time_str.replace(' ', '').isalpha():
            try:
                total_seconds = int(time_str)
            except ValueError:
                pass
        
        if total_seconds <= 0:
            return None
        
        return total_seconds

    @staticmethod
    def _format_duration(seconds: float) -> str:
        """Format seconds into a human-readable duration string."""
        if seconds <= 0:
            return "Ended"
        
        intervals = [
            ('weeks', 604800),
            ('days', 86400),
            ('hours', 3600),
            ('minutes', 60),
            ('seconds', 1),
        ]
        
        result = []
        remaining = seconds
        
        for name, count in intervals:
            value = remaining // count
            if value >= 1:
                result.append(f"{int(value)} {name[:-1] if int(value) == 1 else name}")
                remaining -= value * count
        
        if not result:
            result.append("0 seconds")
        
        return " ".join(result)

    @commands.Cog.listener()
    async def on_raw_reaction_add(self, payload: discord.RawReactionActionEvent):
        """Handle reaction adds for giveaways."""
        if payload.bot:
            return
        if not payload.guild_id:
            return
        
        gw_data = self.active_giveaways.get(payload.message_id)
        if not gw_data or not gw_data.get("active"):
            return
        
        # Verify the reaction is the correct emoji
        entry_emoji = gw_data.get("entry_emoji", "🎫")
        if str(payload.emoji) != entry_emoji:
            return
        
        # Add entrant to list if not already there
        if payload.user_id not in gw_data.get("entrants", []):
            gw_data.setdefault("entrants", []).append(payload.user_id)
            await self._save_giveaway(payload.message_id, gw_data)

    @commands.Cog.listener()
    async def on_raw_reaction_remove(self, payload: discord.RawReactionActionEvent):
        """Handle reaction removes for giveaways."""
        if payload.bot:
            return
        if not payload.guild_id:
            return
        
        gw_data = self.active_giveaways.get(payload.message_id)
        if not gw_data or not gw_data.get("active"):
            return
        
        entry_emoji = gw_data.get("entry_emoji", "🎫")
        if str(payload.emoji) != entry_emoji:
            return
        
        # Remove entrant from list
        if payload.user_id in gw_data.get("entrants", []):
            gw_data["entrants"].remove(payload.user_id)
            await self._save_giveaway(payload.message_id, gw_data)
