import logging
from datetime import datetime, timezone
from typing import Optional, List, Dict

import discord
from discord.ext import commands

from emerald.core import commands as emerald_commands
from emerald.core.config import Config
from emerald.core.utils.chat_formatting import humanize_timedelta, pagify

log = logging.getLogger("emerald.modules.starboard")


class Starboard(commands.Cog):
    """
    Starboard system inspired by MEE6, Nova Bot, and GalaxyBot.
    
    Features:
    - Configurable starboard threshold
    - Custom starboard channels
    - Multiple starboards per category
    - Starboard exclusions (NSFW, bots)
    - Starboard message stats
    - Customizable starboard embeds
    - Auto-star for certain messages
    """

    def __init__(self, bot: emerald_commands.Emerald):
        self.bot = bot
        self.config = Config.get_conf(self, 9847321, force_registration=True)
        
        self.config.register_guild(
            enabled=False,
            starboards={},
            default_threshold=5,
            default_channel=None,
            default_emoji="⭐",
            allow_bots=False,
            allow_nsfw=False,
            exclude_channels=[],
            exclude_roles=[],
            custom_embeds=True,
            ping_on_star=False,
            self_star=True,
            remove_on_unstar=True,
            cooldown=0,
        )
        
        self.config.register_custom("STARBOARD_MSGS", {})
        
        self._starboard_cache: Dict[int, Dict] = {}

    @commands.Cog.listener()
    async def on_reaction_add(self, reaction: discord.Reaction, user: discord.User):
        """Handle reaction adds for starboard."""
        if user.bot and not (await self._check_self_star(reaction.message.guild)):
            return
        
        if not reaction.message.guild:
            return
        
        settings = await self.config.guild(reaction.message.guild).all()
        if not settings.get("enabled", False):
            return
        
        if reaction.emoji not in settings.get("default_emoji", "⭐") and reaction.emoji not in ["⭐", "🌟", "⭐"]:
            return
        
        # Check exclusions
        channel_id = reaction.message.channel.id
        if channel_id in settings.get("exclude_channels", []):
            return
        
        # Check NSFW
        if reaction.message.channel.nsfw and not settings.get("allow_nsfw", False):
            return
        
        # Check threshold
        threshold = settings.get("default_threshold", 5)
        if reaction.count >= threshold:
            await self._add_to_starboard(reaction, settings)

    @commands.Cog.listener()
    async def on_reaction_remove(self, reaction: discord.Reaction, user: discord.User):
        """Handle reaction removal for starboard."""
        if not reaction.message.guild:
            return
        
        settings = await self.config.guild(reaction.message.guild).all()
        if not settings.get("enabled", False):
            return
        
        if not settings.get("remove_on_unstar", True):
            return
        
        # Check if below threshold
        threshold = settings.get("default_threshold", 5)
        if reaction.count < threshold:
            await self._remove_from_starboard(reaction, settings)

    async def _check_self_star(self, guild: Optional[discord.Guild]) -> bool:
        """Check if self-starring is allowed."""
        if not guild:
            return False
        settings = await self.config.guild(guild).all()
        return settings.get("self_star", True)

    async def _add_to_starboard(self, reaction: discord.Reaction, settings: dict):
        """Add a message to the starboard."""
        guild = reaction.message.guild
        channel_id = settings.get("default_channel")
        
        if not channel_id:
            return
        
        channel = guild.get_channel(channel_id)
        if not channel:
            return
        
        # Check if already in starboard
        msg_key = f"{reaction.message.id}"
        existing = await self.config.custom("STARBOARD_MSGS", msg_key).all()
        if existing:
            # Update existing starboard message
            starboard_msg_id = existing.get("starboard_message_id")
            if starboard_msg_id:
                try:
                    starboard_msg = await channel.fetch_message(starboard_msg_id)
                    new_count = reaction.count
                    embed = await self._create_starboard_embed(reaction.message, new_count, settings)
                    await starboard_msg.edit(embed=embed)
                except discord.HTTPException:
                    pass
            return
        
        # Create new starboard message
        embed = await self._create_starboard_embed(reaction.message, reaction.count, settings)
        
        starboard_msg = await channel.send(embed=embed)
        
        if settings.get("ping_on_star", False):
            await channel.send(f"⭐ **{reaction.message.author.display_name}**'s message reached the star threshold!")
        
        await self.config.custom("STARBOARD_MSGS", msg_key).set({
            "guild_id": guild.id,
            "original_message_id": reaction.message.id,
            "original_channel_id": reaction.message.channel.id,
            "starboard_message_id": starboard_msg.id,
            "starboard_channel_id": channel.id,
            "star_count": reaction.count,
        })

    async def _remove_from_starboard(self, reaction: discord.Reaction, settings: dict):
        """Remove a message from the starboard."""
        msg_key = f"{reaction.message.id}"
        existing = await self.config.custom("STARBOARD_MSGS", msg_key).all()
        if not existing:
            return
        
        starboard_msg_id = existing.get("starboard_message_id")
        starboard_channel_id = existing.get("starboard_channel_id")
        
        guild = reaction.message.guild
        
        if starboard_msg_id and starboard_channel_id:
            channel = guild.get_channel(starboard_channel_id)
            if channel:
                try:
                    starboard_msg = await channel.fetch_message(starboard_msg_id)
                    await starboard_msg.delete()
                except discord.HTTPException:
                    pass
        
        await self.config.custom("STARBOARD_MSGS", msg_key).clear()

    async def _create_starboard_embed(self, message: discord.Message, star_count: int, settings: dict) -> discord.Embed:
        """Create a starboard embed for a message."""
        author = message.author
        
        embed = discord.Embed(
            description=message.content if len(message.content) <= 2048 else message.content[:2045] + "...",
            color=discord.Color.gold(),
            timestamp=message.created_at,
        )
        
        embed.set_author(
            name=author.display_name,
            icon_url=author.display_avatar.url,
        )
        
        embed.add_field(name="⭐ Stars", value=f"{star_count}", inline=True)
        
        jump_url = f"https://discord.com/channels/{message.guild.id}/{message.channel.id}/{message.id}"
        embed.add_field(name="Message", value=f"[Jump to message]({jump_url})", inline=True)
        
        # Add image if present
        if message.attachments:
            for attachment in message.attachments:
                if attachment.content_type and attachment.content_type.startswith(("image/", "video/")):
                    embed.set_image(url=attachment.url)
                    break
        
        if settings.get("custom_embeds", True):
            embed.set_footer(text=f"#{message.channel.name}")
        
        return embed

    # ============================================================
    # COMMANDS
    # ============================================================

    @commands.hybrid_group(name="starboard", aliases=["star", "sb"])
    @commands.has_permissions(manage_guild=True)
    async def starboard_config(self, ctx: commands.Context):
        """Configure the starboard system."""
        if ctx.invoked_subcommand is None:
            await ctx.send_help(ctx.command)
            return

    @starboard_config.command(name="enable", aliases=["on"])
    async def sb_enable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).enabled.set(True)
        await ctx.send("✅ Starboard system enabled!")

    @starboard_config.command(name="disable", aliases=["off"])
    async def sb_disable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).enabled.set(False)
        await ctx.send("❌ Starboard system disabled!")

    @starboard_config.command(name="channel", aliases=["set"])
    async def sb_channel(self, ctx: commands.Context, channel: discord.TextChannel = None):
        if channel is None:
            await self.config.guild(ctx.guild).default_channel.set(None)
            await ctx.send("✅ Starboard channel cleared!")
        else:
            await self.config.guild(ctx.guild).default_channel.set(channel.id)
            await ctx.send(f"✅ Starboard channel set to {channel.mention}!")

    @starboard_config.command(name="threshold", aliases=["req", "count"])
    async def sb_threshold(self, ctx: commands.Context, count: int):
        if count < 1 or count > 50:
            return await ctx.send("Threshold must be between 1 and 50!")
        await self.config.guild(ctx.guild).default_threshold.set(count)
        await ctx.send(f"✅ Starboard threshold set to {count}!")

    @starboard_config.command(name="emoji", aliases=["react"])
    async def sb_emoji(self, ctx: commands.Context, emoji: str):
        await self.config.guild(ctx.guild).default_emoji.set(emoji)
        await ctx.send(f"✅ Starboard emoji set to {emoji}!")

    @starboard_config.command(name="selfstar")
    async def sb_selfstar(self, ctx: commands.Context, mode: str = None):
        if mode is None:
            current = await self.config.guild(ctx.guild).self_star()
            return await ctx.send(f"Self-star is currently **{'enabled' if current else 'disabled'}**.")
        mode = mode.lower()
        if mode in ("on", "true", "enable"):
            await self.config.guild(ctx.guild).self_star.set(True)
            await ctx.send("✅ Self-star enabled!")
        elif mode in ("off", "false", "disable"):
            await self.config.guild(ctx.guild).self_star.set(False)
            await ctx.send("✅ Self-star disabled!")

    @starboard_config.command(name="ping")
    async def sb_ping(self, ctx: commands.Context, mode: str = None):
        if mode is None:
            current = await self.config.guild(ctx.guild).ping_on_star()
            return await ctx.send(f"Ping on star is currently **{'enabled' if current else 'disabled'}**.")
        mode = mode.lower()
        if mode in ("on", "true", "enable"):
            await self.config.guild(ctx.guild).ping_on_star.set(True)
            await ctx.send("✅ Ping on star enabled!")
        elif mode in ("off", "false", "disable"):
            await self.config.guild(ctx.guild).ping_on_star.set(False)
            await ctx.send("✅ Ping on star disabled!")

    @starboard_config.command(name="excluded")
    async def sb_excluded(self, ctx: commands.Context):
        excluded_channels = await self.config.guild(ctx.guild).exclude_channels()
        if not excluded_channels:
            return await ctx.send("No channels are excluded from starboard!")
        
        channels = []
        for ch_id in excluded_channels:
            ch = ctx.guild.get_channel(ch_id)
            channels.append(ch.mention if ch else f"Unknown ({ch_id})")
        
        await ctx.send(f"Excluded channels: {', '.join(channels)}")

    @starboard_config.command(name="exclude")
    async def sb_exclude(self, ctx: commands.Context, channel: discord.TextChannel):
        excluded = await self.config.guild(ctx.guild).exclude_channels()
        if channel.id not in excluded:
            excluded.append(channel.id)
            await self.config.guild(ctx.guild).exclude_channels.set(excluded)
            await ctx.send(f"✅ {channel.mention} added to excluded channels!")
        else:
            await ctx.send(f"{channel.mention} is already excluded!")

    @starboard_config.command(name="unexclude")
    async def sb_unexclude(self, ctx: commands.Context, channel: discord.TextChannel):
        excluded = await self.config.guild(ctx.guild).exclude_channels()
        if channel.id in excluded:
            excluded.remove(channel.id)
            await self.config.guild(ctx.guild).exclude_channels.set(excluded)
            await ctx.send(f"✅ {channel.mention} removed from excluded channels!")
        else:
            await ctx.send(f"{channel.mention} is not excluded!")

    @commands.hybrid_command(name="starboardinfo", aliases=["sbstatus", "starinfo"])
    async def sb_info(self, ctx: commands.Context):
        """Show starboard information."""
        settings = await self.config.guild(ctx.guild).all()
        
        embed = discord.Embed(
            title="⭐ Starboard Settings",
            color=discord.Color.gold(),
        )
        embed.add_field(name="Enabled", value="✅" if settings.get("enabled") else "❌", inline=True)
        
        channel_id = settings.get("default_channel")
        if channel_id:
            channel = ctx.guild.get_channel(channel_id)
            embed.add_field(name="Channel", value=channel.mention if channel else "Not found", inline=True)
        else:
            embed.add_field(name="Channel", value="Not set", inline=True)
        
        embed.add_field(name="Threshold", value=settings.get("default_threshold", 5), inline=True)
        embed.add_field(name="Emoji", value=settings.get("default_emoji", "⭐"), inline=True)
        embed.add_field(name="Self-star", value="✅" if settings.get("self_star") else "❌", inline=True)
        embed.add_field(name="Ping on star", value="✅" if settings.get("ping_on_star") else "❌", inline=True)
        embed.add_field(name="Bots", value="✅" if settings.get("allow_bots") else "❌", inline=True)
        
        excluded = settings.get("exclude_channels", [])
        if excluded:
            embed.add_field(name="Excluded Channels", value=str(len(excluded)), inline=True)
        
        await ctx.send(embed=embed)
