import logging
import time
from datetime import datetime, timezone
from typing import Optional, List, Dict

import discord
from discord.ext import commands

from emerald.core import commands as emerald_commands
from emerald.core.config import Config

log = logging.getLogger("emerald.modules.tempvoice")

# Channel name format placeholders
CHANNEL_NAME_PLACEHOLDERS = ["{user}", "{name}", "{server}", "{count}"]


class TempVoice(commands.Cog):
    """
    Temporary Voice Channels system inspired by Nova Bot and GalaxyBot.
    
    Features:
    - Auto-create temporary voice channels
    - Customizable channel name format
    - User limit support
    - Bit rate override
    - NSFW toggle
    - Channel cleanup on last user leave
    - Custom roles for temp channels
    - Owner-only channel visibility
    """

    def __init__(self, bot: emerald_commands.Emerald):
        self.bot = bot
        self.config = Config.get_conf(self, 5729481, force_registration=True)
        
        self.config.register_guild(
            enabled=False,
            creator_channel_id=None,
            channel_name_format="{user}'s channel",
            user_limit=0,
            bit_rate=64000,
            category_id=None,
            delete_empty=True,
            delete_delay=3,
            allow_owner_kick=True,
            allow_owner_limit=True,
            show_join_message=False,
            join_message_template="{user} joined {channel}",
            private_channels=False,
            private_role=None,
        )
        
        self._active_sessions: Dict[int, int] = {}  # channel_id -> creator_id

    @commands.Cog.listener()
    async def on_voice_state_update(self, member: discord.Member, before: discord.VoiceState, after: discord.VoiceState):
        """Handle voice state updates for temp channel creation/cleanup."""
        if not self._ready_check(member.guild):
            return
        
        settings = await self.config.guild(member.guild).all()
        if not settings.get("enabled", False):
            return
        
        creator_channel_id = settings.get("creator_channel_id")
        
        # User joined the creator channel or a temp channel
        if before.channel is None and after.channel is not None:
            if after.channel.id == creator_channel_id:
                await self._create_temp_channel(member, settings)
            return
        
        # User left a channel
        if before.channel is not None and after.channel is None:
            if before.channel.id in self._active_sessions:
                await self._check_and_delete_temp_channel(before.channel, settings)
            return
        
        # User moved between channels
        if before.channel is not None and after.channel is not None:
            if before.channel.id == creator_channel_id and after.channel.id != creator_channel_id:
                await self._create_temp_channel(member, settings)
            elif before.channel.id in self._active_sessions:
                await self._check_and_delete_temp_channel(before.channel, settings)

    def _ready_check(self, guild: discord.Guild) -> bool:
        return guild is not None

    async def _create_temp_channel(self, member: discord.Member, settings: dict):
        """Create a temporary voice channel for the member."""
        guild = member.guild
        
        # Determine category
        category_id = settings.get("category_id")
        category = guild.get_channel(category_id) if category_id else None
        
        # Generate channel name
        name_format = settings.get("channel_name_format", "{user}'s channel")
        channel_name = self._format_channel_name(name_format, member, guild)
        
        # Channel settings
        user_limit = settings.get("user_limit", 0)
        bit_rate = settings.get("bit_rate", 64000)
        
        # Create the channel
        try:
            channel = await guild.create_voice_channel(
                name=channel_name,
                category=category,
                user_limit=user_limit,
                bitrate=min(bit_rate, guild.bitrate_limit),
            )
        except discord.HTTPException:
            log.error(f"Failed to create temp voice channel for {member}")
            return
        
        # Move the creator to the new channel
        try:
            await member.move_to(channel, reason="Temp voice channel creation")
        except discord.HTTPException:
            pass
        
        # Track the session
        self._active_sessions[channel.id] = member.id
        
        # Set up permissions if private
        if settings.get("private_channels", False):
            private_role_id = settings.get("private_role")
            if private_role_id:
                private_role = guild.get_role(private_role_id)
                if private_role:
                    await channel.set_permissions(private_role, connect=True, view_channel=True)
                    await channel.set_permissions(guild.default_role, connect=False, view_channel=False)
        
        # Send join message if enabled
        if settings.get("show_join_message", False) and settings.get("creator_channel_id"):
            creator_channel = guild.get_channel(settings["creator_channel_id"])
            if creator_channel and isinstance(creator_channel, discord.TextChannel):
                msg_template = settings.get("join_message_template", "{user} joined {channel}")
                msg = msg_template.replace("{user}", member.mention).replace("{channel}", channel.mention)
                await creator_channel.send(msg)

    def _format_channel_name(self, name_format: str, member: discord.Member, guild: discord.Guild) -> str:
        """Format the channel name with member info."""
        replacements = {
            "{user}": member.name,
            "{name}": member.display_name,
            "{server}": guild.name,
            "{count}": str(len(member.guild.voice_clients)),
            "{username}": member.name,
            "{displayname}": member.display_name,
        }
        
        for var, value in replacements.items():
            name_format = name_format.replace(var, value)
        
        # Truncate to Discord's limit
        max_length = 100
        if len(name_format) > max_length:
            name_format = name_format[:max_length]
        
        return name_format

    async def _check_and_delete_temp_channel(self, channel: discord.VoiceChannel, settings: dict):
        """Check if a temp channel is empty and delete it."""
        # Check if user has special permissions (allow_owner_kick)
        allow_kick = settings.get("allow_owner_kick", True)
        
        if allow_kick and len(channel.members) == 0:
            # Delete the channel
            delete_delay = settings.get("delete_delay", 3)
            
            if delete_delay > 0:
                await asyncio.sleep(delete_delay)
                # Check again after delay
                if len(channel.members) > 0:
                    return
            
            try:
                await channel.delete(reason="Temp channel cleanup")
            except discord.HTTPException:
                pass
            
            self._active_sessions.pop(channel.id, None)

    # ============================================================
    # COMMANDS
    # ============================================================

    @commands.hybrid_group(name="tempvoice", aliases=["tempv", "tempvc"])
    @commands.has_permissions(manage_guild=True)
    async def tempvoice_config(self, ctx: commands.Context):
        """Configure the temporary voice channels system."""
        if ctx.invoked_subcommand is None:
            await ctx.send_help(ctx.command)
            return

    @tempvoice_config.command(name="enable", aliases=["on"])
    async def tv_enable(self, ctx: commands.Context):
        """Enable the temp voice system."""
        await self.config.guild(ctx.guild).enabled.set(True)
        await ctx.send("✅ Temporary voice channels enabled!")

    @tempvoice_config.command(name="disable", aliases=["off"])
    async def tv_disable(self, ctx: commands.Context):
        """Disable the temp voice system."""
        await self.config.guild(ctx.guild).enabled.set(False)
        await ctx.send("❌ Temporary voice channels disabled!")

    @tempvoice_config.command(name="creator")
    async def tv_creator(self, ctx: commands.Context, channel: discord.VoiceChannel):
        """Set the creator channel for temp voice channels."""
        await self.config.guild(ctx.guild).creator_channel_id.set(channel.id)
        await ctx.send(f"✅ Creator channel set to {channel.mention}! Users will create temp channels from here.")

    @tempvoice_config.command(name="name")
    async def tv_name(self, ctx: commands.Context, *, name_format: str):
        """Set the channel name format.
        Available placeholders: {user}, {name}, {server}, {count}
        """
        valid_placeholders = all(p in name_format or True for p in CHANNEL_NAME_PLACEHOLDERS)
        await self.config.guild(ctx.guild).channel_name_format.set(name_format)
        await ctx.send(f"✅ Channel name format set to: `{name_format}`")

    @tempvoice_config.command(name="limit", aliases=["users"])
    async def tv_limit(self, ctx: commands.Context, limit: int):
        """Set the user limit for temp channels (0 = unlimited)."""
        if limit < 0 or limit > 99:
            return await ctx.send("User limit must be between 0 and 99!")
        await self.config.guild(ctx.guild).user_limit.set(limit)
        await ctx.send(f"✅ User limit set to {limit}!")

    @tempvoice_config.command(name="bitrate")
    async def tv_bitrate(self, ctx: commands.Context, bitrate: int):
        """Set the bitrate for temp channels."""
        if bitrate < 8 or bitrate > 384:
            return await ctx.send("Bitrate must be between 8 and 384 kbps!")
        await self.config.guild(ctx.guild).bit_rate.set(bitrate * 1000)
        await ctx.send(f"✅ Bitrate set to {bitrate} kbps!")

    @tempvoice_config.command(name="category")
    async def tv_category(self, ctx: commands.Context, category: discord.CategoryChannel = None):
        """Set the category for temp channels."""
        if category is None:
            await self.config.guild(ctx.guild).category_id.set(None)
            await ctx.send("✅ Category cleared (channels will appear in main channel list)!")
        else:
            await self.config.guild(ctx.guild).category_id.set(category.id)
            await ctx.send(f"✅ Category set to {category.mention}!")

    @tempvoice_config.command(name="deletemode", aliases=["delete"])
    async def tv_deletemode(self, ctx: commands.Context, mode: str = None):
        """Configure when temp channels are deleted."""
        if mode is None:
            delete_empty = await self.config.guild(ctx.guild).delete_empty()
            delay = await self.config.guild(ctx.guild).delete_delay()
            await ctx.send(f"Delete empty: **{'enabled' if delete_empty else 'disabled'}** | Delay: **{delay}s**")
        elif mode.lower() == "instant":
            await self.config.guild(ctx.guild).delete_empty.set(True)
            await self.config.guild(ctx.guild).delete_delay.set(0)
            await ctx.send("✅ Temp channels will be deleted instantly when empty!")
        elif mode.lower() == "delay":
            await self.config.guild(ctx.guild).delete_delay.set(3)
            await ctx.send("✅ Temp channels will be deleted after 3 seconds when empty!")
        elif mode.lower() == "never":
            await self.config.guild(ctx.guild).delete_empty.set(False)
            await ctx.send("❌ Temp channels will NOT be deleted when empty!")

    @tempvoice_config.command(name="kick", aliases=["ownerkick"])
    async def tv_kick(self, ctx: commands.Context, mode: str = None):
        """Configure owner kick permissions."""
        if mode is None:
            current = await self.config.guild(ctx.guild).allow_owner_kick()
            return await ctx.send(f"Owner kick is currently **{'enabled' if current else 'disabled'}**.")
        mode = mode.lower()
        if mode in ("on", "true", "enable"):
            await self.config.guild(ctx.guild).allow_owner_kick.set(True)
            await ctx.send("✅ Channel owners can kick users!")
        elif mode in ("off", "false", "disable"):
            await self.config.guild(ctx.guild).allow_owner_kick.set(False)
            await ctx.send("❌ Channel owners cannot kick users!")

    @commands.hybrid_command(name="tempvcinfo", aliases=["tempvinfo", "tempvoiceinfo"])
    async def tv_info(self, ctx: commands.Context):
        """Show temp voice settings."""
        settings = await self.config.guild(ctx.guild).all()
        
        embed = discord.Embed(
            title="🔊 Temp Voice Settings",
            color=discord.Color.dark_blue(),
        )
        embed.add_field(name="Enabled", value="✅" if settings.get("enabled") else "❌", inline=True)
        
        creator_id = settings.get("creator_channel_id")
        if creator_id:
            channel = ctx.guild.get_channel(creator_id)
            embed.add_field(name="Creator Channel", value=channel.mention if channel else "Not found", inline=True)
        else:
            embed.add_field(name="Creator Channel", value="Not set", inline=True)
        
        embed.add_field(name="Channel Name", value=settings.get("channel_name_format", "{user}'s channel"), inline=False)
        embed.add_field(name="User Limit", value=settings.get("user_limit", 0) or "Unlimited", inline=True)
        embed.add_field(name="Bitrate", value=f"{settings.get('bit_rate', 64000) // 1000} kbps", inline=True)
        embed.add_field(name="Delete Empty", value="✅" if settings.get("delete_empty") else "❌", inline=True)
        embed.add_field(name="Delete Delay", value=f"{settings.get('delete_delay', 3)}s", inline=True)
        embed.add_field(name="Owner Kick", value="✅" if settings.get("allow_owner_kick") else "❌", inline=True)
        embed.add_field(name="Private Channels", value="✅" if settings.get("private_channels") else "❌", inline=True)
        
        await ctx.send(embed=embed)


import asyncio
