import logging
import random
from datetime import datetime, timezone
from typing import Optional, List, Dict, Any

import discord
from discord.ext import commands

from emerald.core import commands as emerald_commands
from emerald.core.config import Config

log = logging.getLogger("emerald.modules.welcome")


class Welcome(commands.Cog):
    """
    Welcome/Goodbye system inspired by ProBot, Nova Bot, GalaxyBot, and MEE6.
    
    Features:
    - Customizable welcome messages with embeds
    - Welcome images with avatar overlays
    - Goodbye/farewell messages
    - DM messages
    - Role assignment on join
    - Verification system
    - Welcome channels
    - Template-based messages
    """

    def __init__(self, bot: emerald_commands.Emerald):
        self.bot = bot
        self.config = Config.get_conf(self, 8734621, force_registration=True)
        
        self.config.register_guild(
            enabled=False,
            welcome_channel=None,
            welcome_message=None,
            welcome_embed=True,
            welcome_embed_title="Welcome!",
            welcome_embed_description="Welcome to {server}, {user}!",
            welcome_embed_color="#50C878",
            welcome_embed_thumbnail=True,
            welcome_embed_image=False,
            welcome_embed_footer=True,
            dm_enabled=False,
            dm_message=None,
            dm_embed=False,
            auto_role=None,
            auto_role_delay=0,
            auto_roles=[],
            verification_enabled=False,
            verification_channel=None,
            verification_message="Please click the button below to verify you're human!",
            verification_role=None,
            verification_timeout=0,
            goodbye_enabled=False,
            goodbye_channel=None,
            goodbye_message="Goodbye, {user}. We hope to see you again!",
            goodbye_embed=True,
            delete_images=True,
            use_buttons=False,
        )

    async def cog_load(self):
        pass

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        """Handle new member joining."""
        if not member.bot:
            await self._send_welcome(member)
        await self._handle_auto_role(member)
        await self._handle_verification(member)

    @commands.Cog.listener()
    async def on_member_remove(self, member: discord.Member):
        """Handle member leaving."""
        await self._send_goodbye(member)

    async def _send_welcome(self, member: discord.Member):
        """Send a welcome message."""
        guild = member.guild
        settings = await self.config.guild(guild).all()
        
        if not settings.get("enabled", False):
            return
        
        channel_id = settings.get("welcome_channel")
        if not channel_id:
            channel_id = guild.system_channel.id if guild.system_channel else None
        
        if not channel_id:
            return
        
        channel = guild.get_channel(channel_id)
        if not channel:
            return
        
        # Build welcome message
        if settings.get("welcome_embed", True):
            embed = discord.Embed(
                title=settings.get("welcome_embed_title", "Welcome!"),
                color=discord.Color.from_str(settings.get("welcome_embed_color", "#50C878")),
                timestamp=datetime.now(timezone.utc),
            )
            
            description = settings.get("welcome_embed_description", "Welcome to {server}, {user}!")
            description = self._replace_variables(description, guild, member)
            embed.description = description
            
            if settings.get("welcome_embed_thumbnail", True):
                embed.set_thumbnail(url=member.display_avatar.url)
            
            if settings.get("welcome_embed_image", False):
                try:
                    embed.set_image(url=member.display_avatar.url)
                except Exception:
                    pass
            
            if settings.get("welcome_embed_footer", True):
                embed.set_footer(text=f"Member #{guild.member_count}")
            
            # Add fields
            embed.add_field(name="Account Created", value=f"<t:{int(member.created_at.timestamp())}:R>", inline=True)
            embed.add_field(name="Registration", value=f"<t:{int(member.joined_at.timestamp())}:R>", inline=True)
            embed.add_field(name="User ID", value=member.id, inline=True)
            
            if settings.get("welcome_message"):
                msg = self._replace_variables(settings["welcome_message"], guild, member)
                await channel.send(content=msg, embed=embed)
            else:
                await channel.send(embed=embed)
        else:
            message = settings.get("welcome_message", "Welcome {user}!")
            message = self._replace_variables(message, guild, member)
            await channel.send(content=message)

    async def _send_goodbye(self, member: discord.Member):
        """Send a goodbye message."""
        guild = member.guild
        settings = await self.config.guild(guild).all()
        
        if not settings.get("goodbye_enabled", False):
            return
        
        channel_id = settings.get("goodbye_channel")
        if not channel_id:
            return
        
        channel = guild.get_channel(channel_id)
        if not channel:
            return
        
        message = settings.get("goodbye_message", "Goodbye, {user}!")
        message = self._replace_variables(message, guild, member)
        
        if settings.get("welcome_embed", True):
            embed = discord.Embed(
                title="Goodbye!",
                description=message,
                color=discord.Color.red(),
                timestamp=datetime.now(timezone.utc),
            )
            if settings.get("welcome_embed_thumbnail", True):
                embed.set_thumbnail(url=member.display_avatar.url)
            await channel.send(embed=embed)
        else:
            await channel.send(content=message)

    async def _handle_auto_role(self, member: discord.Member):
        """Handle auto-role assignment."""
        guild = member.guild
        settings = await self.config.guild(guild).all()
        
        auto_roles = settings.get("auto_roles", [])
        if not auto_roles:
            auto_role = settings.get("auto_role")
            if auto_role:
                auto_roles = [auto_role]
        
        if not auto_roles:
            return
        
        delay = settings.get("auto_role_delay", 0)
        
        if delay > 0:
            await asyncio.sleep(delay)
        
        for role_id in auto_roles:
            role = guild.get_role(role_id)
            if role:
                try:
                    await member.add_roles(role, reason="Auto-role on join")
                except discord.HTTPException:
                    pass

    async def _handle_verification(self, member: discord.Member):
        """Handle verification system."""
        guild = member.guild
        settings = await self.config.guild(guild).all()
        
        if not settings.get("verification_enabled", False):
            return
        
        # If member has verification role already, skip
        verification_role = settings.get("verification_role")
        if verification_role:
            role = guild.get_role(verification_role)
            if role and role in member.roles:
                return
        
        channel_id = settings.get("verification_channel")
        if not channel_id:
            return
        
        channel = guild.get_channel(channel_id)
        if not channel:
            return
        
        view = VerificationView(member, settings)
        message_text = settings.get("verification_message", "Please click the button below to verify!")
        
        embed = discord.Embed(
            title="✅ Verification",
            description=message_text,
            color=discord.Color.green(),
        )
        
        await channel.send(embed=embed, view=view)

    def _replace_variables(self, template: str, guild: discord.Guild, member: discord.Member) -> str:
        """Replace variables in a template message."""
        replacements = {
            "{user}": member.mention,
            "{username}": member.name,
            "{displayname}": member.display_name,
            "{userid}": str(member.id),
            "{server}": guild.name,
            "{serverid}": str(guild.id),
            "{membercount}": str(guild.member_count),
            "{created}": member.created_at.strftime("%Y-%m-%d"),
            "{timestamp}": str(int(datetime.now(timezone.utc).timestamp())),
            "{emoji}": "🎉",
        }
        
        for var, value in replacements.items():
            template = template.replace(var, str(value))
        
        return template

    # ============================================================
    # COMMANDS
    # ============================================================

    @commands.hybrid_command(name="welcome", aliases=["welc"])
    @commands.has_permissions(manage_guild=True)
    async def welcome(self, ctx: commands.Context):
        """Welcome configuration commands."""
        await ctx.send_help(ctx.command)

    @commands.hybrid_group(name="setwelcome", aliases=["setwelc"])
    @commands.has_permissions(manage_guild=True)
    async def setwelcome(self, ctx: commands.Context):
        """Set welcome message configuration."""
        if ctx.invoked_subcommand is None:
            await ctx.send_help(ctx.command)
            return

    @setwelcome.command(name="enable", aliases=["on"])
    async def welc_enable(self, ctx: commands.Context):
        """Enable the welcome system."""
        await self.config.guild(ctx.guild).enabled.set(True)
        await ctx.send("✅ Welcome system enabled!")

    @setwelcome.command(name="disable", aliases=["off"])
    async def welc_disable(self, ctx: commands.Context):
        """Disable the welcome system."""
        await self.config.guild(ctx.guild).enabled.set(False)
        await ctx.send("❌ Welcome system disabled!")

    @setwelcome.command(name="channel")
    async def welc_channel(self, ctx: commands.Context, channel: discord.TextChannel = None):
        """Set the welcome channel."""
        if channel is None:
            await self.config.guild(ctx.guild).welcome_channel.set(None)
            await ctx.send("✅ Welcome channel cleared (will use system channel)!")
        else:
            await self.config.guild(ctx.guild).welcome_channel.set(channel.id)
            await ctx.send(f"✅ Welcome channel set to {channel.mention}!")

    @setwelcome.command(name="message")
    async def welc_message(self, ctx: commands.Context, *, message: str):
        """Set a custom welcome message."""
        await self.config.guild(ctx.guild).welcome_message.set(message)
        await ctx.send("✅ Welcome message set!")

    @setwelcome.command(name="embed")
    async def welc_embed(self, ctx: commands.Context, title: str = None, *, description: str = None):
        """Configure welcome embed."""
        if title:
            await self.config.guild(ctx.guild).welcome_embed_title.set(title)
        if description:
            await self.config.guild(ctx.guild).welcome_embed_description.set(description)
        await ctx.send("✅ Welcome embed configured!")

    @setwelcome.command(name="color")
    async def welc_color(self, ctx: commands.Context, color: str = None):
        """Set the welcome embed color."""
        if color is None:
            await self.config.guild(ctx.guild).welcome_embed_color.set("#50C878")
            await ctx.send("✅ Welcome color reset to default!")
        else:
            await self.config.guild(ctx.guild).welcome_embed_color.set(color)
            await ctx.send(f"✅ Welcome color set to {color}!")

    @setwelcome.command(name="thumbnail", aliases=["thumb"])
    async def welc_thumbnail(self, ctx: commands.Context, mode: str = "toggle"):
        """Toggle welcome embed thumbnail."""
        if mode.lower() == "on":
            await self.config.guild(ctx.guild).welcome_embed_thumbnail.set(True)
        elif mode.lower() == "off":
            await self.config.guild(ctx.guild).welcome_embed_thumbnail.set(False)
        else:
            current = await self.config.guild(ctx.guild).welcome_embed_thumbnail()
            await self.config.guild(ctx.guild).welcome_embed_thumbnail.set(not current)
        await ctx.send("✅ Welcome thumbnail toggled!")

    @setwelcome.command(name="image", aliases=["banner"])
    async def welc_image(self, ctx: commands.Context, mode: str = "toggle"):
        """Toggle welcome embed image."""
        if mode.lower() == "on":
            await self.config.guild(ctx.guild).welcome_embed_image.set(True)
        elif mode.lower() == "off":
            await self.config.guild(ctx.guild).welcome_embed_image.set(False)
        else:
            current = await self.config.guild(ctx.guild).welcome_embed_image()
            await self.config.guild(ctx.guild).welcome_embed_image.set(not current)
        await ctx.send("✅ Welcome image toggled!")

    @setwelcome.command(name="footer")
    async def welc_footer(self, ctx: commands.Context, mode: str = "toggle"):
        """Toggle welcome embed footer."""
        if mode.lower() == "on":
            await self.config.guild(ctx.guild).welcome_embed_footer.set(True)
        elif mode.lower() == "off":
            await self.config.guild(ctx.guild).welcome_embed_footer.set(False)
        else:
            current = await self.config.guild(ctx.guild).welcome_embed_footer()
            await self.config.guild(ctx.guild).welcome_embed_footer.set(not current)
        await ctx.send("✅ Welcome footer toggled!")

    @setwelcome.command(name="dm")
    async def welc_dm(self, ctx: commands.Context, enabled: bool = None, *, message: str = None):
        """Configure DM welcome."""
        if enabled is not None:
            await self.config.guild(ctx.guild).dm_enabled.set(enabled)
        if message:
            await self.config.guild(ctx.guild).dm_message.set(message)
        await ctx.send("✅ DM settings updated!")

    @setwelcome.command(name="autoleader", aliases=["autoleaders"])
    async def welc_autoleader(self, ctx: commands.Context, role: discord.Role = None):
        """Set auto role on join."""
        if role is None:
            await self.config.guild(ctx.guild).auto_role.set(None)
            await self.config.guild(ctx.guild).auto_roles.set([])
            await ctx.send("✅ Auto roles cleared!")
        else:
            await self.config.guild(ctx.guild).auto_role.set(role.id)
            current_roles = await self.config.guild(ctx.guild).auto_roles()
            if role.id not in current_roles:
                current_roles.append(role.id)
            await self.config.guild(ctx.guild).auto_roles.set(current_roles)
            await ctx.send(f"✅ Auto role set to {role.mention}!")

    @setwelcome.command(name="delay", aliases=["autodelay"])
    async def welc_delay(self, ctx: commands.Context, seconds: int):
        """Set auto-role delay in seconds."""
        if seconds < 0 or seconds > 3600:
            return await ctx.send("Delay must be between 0 and 3600 seconds!")
        await self.config.guild(ctx.guild).auto_role_delay.set(seconds)
        await ctx.send(f"✅ Auto-role delay set to {seconds}s!")

    @commands.hybrid_group(name="setgoodbye", aliases=["setbye"])
    @commands.has_permissions(manage_guild=True)
    async def setgoodbye(self, ctx: commands.Context):
        """Configure goodbye messages."""
        if ctx.invoked_subcommand is None:
            await ctx.send_help(ctx.command)
            return

    @setgoodbye.command(name="enable")
    async def bye_enable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).goodbye_enabled.set(True)
        await ctx.send("✅ Goodbye messages enabled!")

    @setgoodbye.command(name="disable")
    async def bye_disable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).goodbye_enabled.set(False)
        await ctx.send("❌ Goodbye messages disabled!")

    @setgoodbye.command(name="channel")
    async def bye_channel(self, ctx: commands.Context, channel: discord.TextChannel = None):
        if channel is None:
            await self.config.guild(ctx.guild).goodbye_channel.set(None)
            await ctx.send("✅ Goodbye channel cleared!")
        else:
            await self.config.guild(ctx.guild).goodbye_channel.set(channel.id)
            await ctx.send(f"✅ Goodbye channel set to {channel.mention}!")

    @setgoodbye.command(name="message")
    async def bye_message(self, ctx: commands.Context, *, message: str):
        await self.config.guild(ctx.guild).goodbye_message.set(message)
        await ctx.send("✅ Goodbye message set!")

    @commands.hybrid_command(name="welcomeinfo", aliases=["welcinfo"])
    async def welcome_info(self, ctx: commands.Context):
        """Show welcome settings."""
        settings = await self.config.guild(ctx.guild).all()
        
        embed = discord.Embed(
            title="⚙️ Welcome Settings",
            color=discord.Color.dark_green(),
        )
        embed.add_field(name="Enabled", value="✅" if settings.get("enabled") else "❌", inline=True)
        
        channel_id = settings.get("welcome_channel")
        if channel_id:
            channel = ctx.guild.get_channel(channel_id)
            embed.add_field(name="Channel", value=channel.mention if channel else "Not found", inline=True)
        else:
            embed.add_field(name="Channel", value="Default (system)", inline=True)
        
        embed.add_field(name="Embed", value="✅" if settings.get("welcome_embed") else "❌", inline=True)
        embed.add_field(name="DM", value="✅" if settings.get("dm_enabled") else "❌", inline=True)
        
        auto_roles = settings.get("auto_roles", [])
        if auto_roles:
            roles = " ".join(f"<@&{r}>" for r in auto_roles[:3])
            if len(auto_roles) > 3:
                roles += f" +{len(auto_roles) - 3}"
            embed.add_field(name="Auto Roles", value=roles, inline=True)
        
        embed.add_field(name="Goodbye", value="✅" if settings.get("goodbye_enabled") else "❌", inline=True)
        
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="testwelcome", aliases=["testwelc"])
    async def test_welcome(self, ctx: commands.Context):
        """Test the welcome message."""
        await self._send_welcome(ctx.author)
        await ctx.send("✅ Welcome message sent!")

    @commands.hybrid_command(name="testgoodbye", aliases=["testbye"])
    async def test_goodbye(self, ctx: commands.Context):
        """Test the goodbye message."""
        await self._send_goodbye(ctx.author)
        await ctx.send("✅ Goodbye message sent!")


class VerificationView(discord.ui.View):
    def __init__(self, member: discord.Member, settings: dict):
        super().__init__(timeout=None)
        self.member = member
        self.settings = settings

    @discord.ui.button(label="Verify", style=discord.ButtonStyle.success, emoji="✅")
    async def verify(self, interaction: discord.Interaction, button: discord.ui.Button):
        verification_role = self.settings.get("verification_role")
        if verification_role:
            role = interaction.guild.get_role(verification_role)
            if role:
                try:
                    await self.member.add_roles(role, reason="Verification completed")
                    await interaction.response.send_message("✅ You have been verified!", ephemeral=True)
                except discord.HTTPException:
                    await interaction.response.send_message("❌ Failed to verify!", ephemeral=True)
            else:
                await interaction.response.send_message("⚠️ Verification role not found!", ephemeral=True)
        else:
            await interaction.response.send_message("⚠️ No verification role configured!", ephemeral=True)


import asyncio
