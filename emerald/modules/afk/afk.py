import asyncio
import logging
import time
from datetime import datetime, timezone
from typing import Optional, Dict

import discord
from discord.ext import commands

from emerald.core import commands as emerald_commands
from emerald.core.config import Config

log = logging.getLogger("emerald.modules.afk")


class AFK(commands.Cog):
    """
    AFK system inspired by MEE6 and Nova Bot.
    
    Features:
    - Custom AFK messages
    - Auto nickname prefix [AFK]
    - Auto-reply to mentions
    - DM forwarding
    - AFK timeout
    - Return message
    - Image attachments support
    """

    def __init__(self, bot: emerald_commands.Emerald):
        self.bot = bot
        self.config = Config.get_conf(self, 4729103, force_registration=True)
        
        self.config.register_guild(
            enabled=False,
            auto_prefix=True,
            prefix_text="[AFK]",
            reply_to_mentions=True,
            reply_in_dms=False,
            clear_messages=False,
            afk_timeout=0,  # 0 = no timeout
            return_message="Welcome back, {user}! You were away for {duration}.",
        )
        
        self.config.register_user(
            afk=False,
            afk_message=None,
            afk_start_time=None,
            afk_guild_id=None,
            original_nick=None,
        )

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        """Handle AFK auto-replies."""
        if message.author.bot:
            return
        
        # Check if sender is AFK
        sender_afk = await self.config.user(message.author).afk()
        if sender_afk:
            return await self._unafk(message.author)
        
        # Check if anyone mentioned is AFK
        if not message.guild:
            return
        
        settings = await self.config.guild(message.guild).all()
        if not settings.get("enabled", False):
            return
        
        for user in message.mentions:
            if user.bot:
                continue
            
            user_afk = await self.config.user(user).afk()
            if not user_afk:
                continue
            
            afk_guild_id = await self.config.user(user).afk_guild_id()
            if afk_guild_id != message.guild.id:
                continue
            
            afk_message = await self.config.user(user).afk_message()
            start_time = await self.config.user(user).afk_start_time()
            
            if start_time:
                elapsed = int(time.time() - start_time)
                duration = self._format_duration(elapsed)
            else:
                duration = "a while"
            
            embed = discord.Embed(
                title="🔕 User is AFK",
                description=f"{user.mention} is currently AFK!\n{duration} ago",
                color=discord.Color.dark_gray(),
            )
            
            if afk_message:
                embed.add_field(name="Message", value=afk_message, inline=False)
            
            embed.set_thumbnail(url=user.display_avatar.url)
            embed.set_footer(text="React with ❌ to not see this again")
            
            try:
                await message.reply(embed=embed, mention_author=False)
            except discord.HTTPException:
                pass

    @commands.Cog.listener()
    async def on_guild_channel_send(self, channel: discord.abc.Messageable, message: discord.Message):
        """Check for AFK user sending messages."""
        if message.author.bot:
            return
        
        user_afk = await self.config.user(message.author).afk()
        if not user_afk:
            return
        
        await self._unafk(message.author)

    async def _unafk(self, user: discord.Member, guild: discord.Guild = None):
        """Remove AFK status from a user."""
        was_afk = await self.config.user(user).afk()
        if not was_afk:
            return
        
        settings = await self.config.guild(guild).all() if guild else {}
        prefix_text = settings.get("prefix_text", "[AFK]") if settings else "[AFK]"
        
        # Restore nickname
        original_nick = await self.config.user(user).original_nick()
        if settings.get("auto_prefix", True) and original_nick:
            try:
                await user.edit(nick=original_nick, reason="AFK ended")
            except discord.Forbidden:
                pass
        elif settings.get("auto_prefix", True) and not original_nick:
            if user.nick and prefix_text in user.nick:
                try:
                    await user.edit(nick=user.nick.replace(prefix_text, "").strip(), reason="AFK ended")
                except discord.Forbidden:
                    pass
        
        # Calculate duration
        start_time = await self.config.user(user).afk_start_time()
        if start_time:
            elapsed = int(time.time() - start_time)
            duration = self._format_duration(elapsed)
        else:
            duration = "a while"
        
        # Clear AFK status
        await self.config.user(user).afk.set(False)
        await self.config.user(user).afk_message.set(None)
        await self.config.user(user).afk_start_time.set(None)
        await self.config.user(user).afk_guild_id.set(None)
        await self.config.user(user).original_nick.set(None)
        
        # Send return message
        if settings.get("return_message") and guild:
            channel = guild.system_channel or guild.get_channel(guild.system_channel.id) if guild.system_channel else None
            if channel and channel.permissions_for(guild.me).send_messages:
                return_msg = settings["return_message"]
                return_msg = return_msg.replace("{user}", user.mention)
                return_msg = return_msg.replace("{duration}", duration)
                await channel.send(f"👋 {return_msg}")

    def _format_duration(self, seconds: int) -> str:
        """Format seconds into a human-readable duration."""
        if seconds < 60:
            return f"{seconds} seconds"
        elif seconds < 3600:
            return f"{seconds // 60} minutes"
        elif seconds < 86400:
            return f"{seconds // 3600} hours and {seconds % 3600 // 60} minutes"
        else:
            days = seconds // 86400
            hours = seconds % 86400 // 3600
            return f"{days} days and {hours} hours"

    # ============================================================
    # COMMANDS
    # ============================================================

    @commands.hybrid_command(name="afk", aliases=["away"])
    async def afk(self, ctx: commands.Context, *, message: str = "I'm away from my keyboard right now!"):
        """
        Set yourself as AFK.
        
        Usage: `!afk [message]`
        """
        settings = await self.config.guild(ctx.guild).all()
        if ctx.guild and not settings.get("enabled", True):
            if not ctx.author.guild_permissions.manage_guild:
                return await ctx.send("AFK system is not enabled on this server!")
        
        # Check if already AFK
        already_afk = await self.config.user(ctx.author).afk()
        if already_afk:
            await self._unafk(ctx.author, ctx.guild)
            await ctx.send("✅ You are no longer AFK.")
            return
        
        # Set AFK status
        await self.config.user(ctx.author).afk.set(True)
        await self.config.user(ctx.author).afk_message.set(message)
        await self.config.user(ctx.author).afk_start_time.set(time.time())
        await self.config.user(ctx.author).afk_guild_id.set(ctx.guild.id)
        
        # Save original nickname
        if ctx.guild:
            await self.config.user(ctx.author).original_nick.set(ctx.author.nick)
            
            # Set AFK nickname
            prefix_text = settings.get("prefix_text", "[AFK]")
            if settings.get("auto_prefix", True):
                try:
                    new_nick = f"{prefix_text} {ctx.author.display_name}" if ctx.author.nick else None
                    if new_nick and len(new_nick) <= 32:
                        await ctx.author.edit(nick=new_nick, reason="AFK set")
                except discord.Forbidden:
                    pass
        
        embed = discord.Embed(
            title="🔕 AFK Mode Enabled",
            description=f"Your AFK message has been set.\n\n**Message:** {message}\n\nMentions will be auto-replied while you're away.",
            color=discord.Color.dark_gray(),
        )
        
        # Set bot status
        if ctx.guild:
            embed.add_field(name="Server", value=ctx.guild.name, inline=False)
        
        await ctx.send(embed=embed)

    @commands.hybrid_group(name="afksettings", aliases=["afkset"])
    @commands.has_permissions(manage_guild=True)
    async def afk_config(self, ctx: commands.Context):
        """Configure the AFK system."""
        if ctx.invoked_subcommand is None:
            await ctx.send_help(ctx.command)
            return

    @afk_config.command(name="enable")
    async def afk_enable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).enabled.set(True)
        await ctx.send("✅ AFK system enabled!")

    @afk_config.command(name="disable")
    async def afk_disable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).enabled.set(False)
        await ctx.send("❌ AFK system disabled!")

    @afk_config.command(name="prefix", aliases=["nick"])
    async def afk_prefix(self, ctx: commands.Context, *, prefix: str = None):
        """Set the AFK nickname prefix."""
        if prefix is None:
            await self.config.guild(ctx.guild).prefix_text.set("[AFK]")
            await ctx.send("✅ AFK prefix reset to default!")
        else:
            if len(prefix) > 10:
                return await ctx.send("Prefix must be 10 characters or less!")
            await self.config.guild(ctx.guild).prefix_text.set(prefix)
            await ctx.send(f"✅ AFK prefix set to `{prefix}`!")

    @afk_config.command(name="timeout")
    async def afk_timeout(self, ctx: commands.Context, hours: int = 0):
        """Set the AFK timeout (0 = no timeout)."""
        if hours < 0 or hours > 336:  # Max 2 weeks
            return await ctx.send("Timeout must be between 0 and 336 hours!")
        await self.config.guild(ctx.guild).afk_timeout.set(hours * 3600)
        if hours == 0:
            await ctx.send("✅ AFK timeout disabled!")
        else:
            await ctx.send(f"✅ AFK timeout set to {hours} hours!")

    @afk_config.command(name="return", aliases=["returnmsg"])
    async def afk_return(self, ctx: commands.Context, *, message: str = None):
        """Set the return message format."""
        if message is None:
            await self.config.guild(ctx.guild).return_message.set("Welcome back, {user}! You were away for {duration}.")
            await ctx.send("✅ Return message reset to default!")
        else:
            await self.config.guild(ctx.guild).return_message.set(message)
            await ctx.send("✅ Return message set!")

    @afk_config.command(name="settings", aliases=["show"])
    async def afk_settings(self, ctx: commands.Context):
        """Show AFK settings."""
        settings = await self.config.guild(ctx.guild).all()
        
        embed = discord.Embed(
            title="⚙️ AFK Settings",
            color=discord.Color.dark_gray(),
        )
        embed.add_field(name="Enabled", value="✅" if settings.get("enabled") else "❌", inline=True)
        embed.add_field(name="Auto Prefix", value="✅" if settings.get("auto_prefix") else "❌", inline=True)
        embed.add_field(name="Prefix Text", value=settings.get("prefix_text", "[AFK]"), inline=True)
        embed.add_field(name="Reply to Mentions", value="✅" if settings.get("reply_to_mentions") else "❌", inline=True)
        embed.add_field(name="DM Replies", value="✅" if settings.get("reply_in_dms") else "❌", inline=True)
        timeout = settings.get("afk_timeout", 0)
        embed.add_field(name="Timeout", value=f"{timeout // 3600} hours" if timeout > 0 else "None", inline=True)
        embed.add_field(name="Return Message", value=f"```{settings.get('return_message', 'Welcome back!')[:100]}```", inline=False)
        
        await ctx.send(embed=embed)
