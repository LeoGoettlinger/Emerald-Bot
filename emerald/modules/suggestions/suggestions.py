import logging
from datetime import datetime, timezone
from typing import Optional, List, Dict

import discord
from discord.ext import commands

from emerald.core import commands as emerald_commands
from emerald.core.config import Config

log = logging.getLogger("emerald.modules.suggestions")


class Suggestions(commands.Cog):
    """
    Suggestions system inspired by GalaxyBot and ProBot.
    
    Features:
    - Suggestion submission with embeds
    - Upvote/downvote reactions
    - Status tracking (Pending, Accepted, Rejected, In Progress)
    - Custom status emojis
    - Suggestion stats
    - Cooldown between suggestions
    - Anonymous suggestions
    - NSFW channel support
    """

    def __init__(self, bot: emerald_commands.Emerald):
        self.bot = bot
        self.config = Config.get_conf(self, 3847521, force_registration=True)
        
        self.config.register_guild(
            enabled=False,
            suggestion_channel=None,
            up_emoji="👍",
            down_emoji="👎",
            auto_react=True,
            color="#50C878",
            show_author=True,
            anonymous=False,
            cooldown=3600,
            min_length=10,
            statuses={
                "pending": {"emoji": "🟡", "name": "Pending"},
                "accepted": {"emoji": "🟢", "name": "Accepted"},
                "rejected": {"emoji": "🔴", "name": "Rejected"},
                "in_progress": {"emoji": "🔵", "name": "In Progress"},
                "implemented": {"emoji": "✅", "name": "Implemented"},
            },
            custom_statuses={},
        )
        
        self.config.register_user(
            last_suggestion=0,
        )
        
        self.config.register_custom("SUGGESTIONS", {})

    @commands.Cog.listener()
    async def on_raw_reaction_add(self, payload: discord.RawReactionActionEvent):
        """Handle suggestion voting."""
        if payload.bot:
            return
        
        # Check if this is a suggestion message
        suggestion_data = await self.config.custom("SUGGESTIONS", str(payload.message_id)).all()
        if not suggestion_data:
            return
        
        guild = self.bot.get_guild(payload.guild_id)
        if not guild:
            return
        
        # Toggle vote - remove user's previous vote on the opposite emoji
        settings = await self.config.guild(guild).all()
        up_emoji = settings.get("up_emoji", "👍")
        down_emoji = settings.get("down_emoji", "👎")
        
        message = await self.bot.get_channel(payload.channel_id).fetch_message(payload.message_id)
        
        votr_ids = suggestion_data.get("voters_up", [])
        down_voter_ids = suggestion_data.get("voters_down", [])
        
        if str(payload.emoji) == up_emoji:
            if payload.user_id in voter_ids:
                await message.remove_reaction(up_emoji, payload.user_id)
                voter_ids.remove(payload.user_id)
            else:
                if payload.user_id in down_voter_ids:
                    down_voter_ids.remove(payload.user_id)
                    await message.remove_reaction(down_emoji, payload.user_id)
                voter_ids.append(payload.user_id)
        elif str(payload.emoji) == down_emoji:
            if payload.user_id in down_voter_ids:
                await message.remove_reaction(down_emoji, payload.user_id)
                down_voter_ids.remove(payload.user_id)
            else:
                if payload.user_id in voter_ids:
                    voter_ids.remove(payload.user_id)
                    await message.remove_reaction(up_emoji, payload.user_id)
                down_voter_ids.append(payload.user_id)
        
        # Update vote count in embed
        upvotes = len(voter_ids)
        downvotes = len(down_voter_ids)
        
        embeds = message.embeds
        if embeds:
            embed = embeds[0]
            for i, field in enumerate(embed.fields):
                if field.name.startswith("👍") or field.name.startswith("Upvotes"):
                    embed.set_field_at(i, name="👍 Upvotes", value=str(upvotes), inline=True)
                elif field.name.startswith("👎") or field.name.startswith("Downvotes"):
                    embed.set_field_at(i, name="👎 Downvotes", value=str(downvotes), inline=True)
            
            await message.edit(embed=embed)
        
        await self.config.custom("SUGGESTIONS", str(payload.message_id)).set_raw("voters_up", value=voter_ids)
        await self.config.custom("SUGGESTIONS", str(payload.message_id)).set_raw("voters_down", value=down_voter_ids)

    # ============================================================
    # COMMANDS
    # ============================================================

    @commands.hybrid_command(name="suggest", aliases=["suggestion"])
    async def suggest(self, ctx: commands.Context, *, suggestion: str = None):
        """Submit a suggestion or view suggestion commands."""
        if suggestion is None:
            await ctx.send_help(ctx.command)
            return
        
        await self._create_suggestion(ctx, suggestion)

    @commands.hybrid_group(name="suggestion", aliases=["suggestions", "sug"])
    @commands.has_permissions(manage_guild=True)
    async def suggestion_config(self, ctx: commands.Context):
        """Suggestion configuration commands."""
        if ctx.invoked_subcommand is None:
            await ctx.send_help(ctx.command)
            return

    @suggestion_config.command(name="enable")
    async def sug_enable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).enabled.set(True)
        await ctx.send("✅ Suggestion system enabled!")

    @suggestion_config.command(name="disable")
    async def sug_disable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).enabled.set(False)
        await ctx.send("❌ Suggestion system disabled!")

    @suggestion_config.command(name="channel")
    async def sug_channel(self, ctx: commands.Context, channel: discord.TextChannel = None):
        if channel is None:
            await self.config.guild(ctx.guild).suggestion_channel.set(None)
            await ctx.send("✅ Suggestion channel cleared!")
        else:
            await self.config.guild(ctx.guild).suggestion_channel.set(channel.id)
            await ctx.send(f"✅ Suggestion channel set to {channel.mention}!")

    @suggestion_config.command(name="emojis")
    async def sug_emojis(self, ctx: commands.Context, up: str = None, down: str = None):
        if up:
            await self.config.guild(ctx.guild).up_emoji.set(up)
        if down:
            await self.config.guild(ctx.guild).down_emoji.set(down)
        await ctx.send("✅ Suggestion emojis updated!")

    @suggestion_config.command(name="status")
    async def sug_status(self, ctx: commands.Context, message_id: int, status: str, *, reason: str = None):
        """Update a suggestion's status."""
        suggestion_data = await self.config.custom("SUGGESTIONS", str(message_id)).all()
        if not suggestion_data:
            return await ctx.send("Suggestion not found!")
        
        statuses = await self.config.guild(ctx.guild).statuses()
        if status.lower() not in statuses:
            return await ctx.send(f"Invalid status! Available: {', '.join(statuses.keys())}")
        
        status_data = statuses[status.lower()]
        suggestion_data["status"] = status.lower()
        if reason:
            suggestion_data["status_reason"] = reason
        
        await self.config.custom("SUGGESTIONS", str(message_id)).set(suggestion_data)
        
        # Update the suggestion message
        channel = ctx.guild.get_channel(suggestion_data["channel_id"])
        if channel:
            try:
                message = await channel.fetch_message(message_id)
                embed = message.embeds[0] if message.embeds else None
                if embed:
                    status_emoji = status_data.get("emoji", "🟡")
                    status_name = status_data.get("name", status.lower())
                    embed.set_field_at(0, name=f"{status_emoji} Status", value=status_name, inline=True)
                    if reason:
                        for i, field in enumerate(embed.fields):
                            if field.name == "Reason":
                                embed.set_field_at(i, name="Reason", value=reason, inline=False)
                                break
                        else:
                            embed.add_field(name="Reason", value=reason, inline=False)
                    await message.edit(embed=embed)
                    await ctx.send(f"✅ Suggestion status updated to **{status_name}**!")
            except discord.HTTPException:
                pass

    @suggestion_config.command(name="list", aliases=["all"])
    async def sug_list(self, ctx: commands.Context):
        """List all suggestions in the server."""
        all_suggestions = await self.config.custom("SUGGESTIONS").all()
        
        embed = discord.Embed(
            title="💡 Suggestions",
            color=discord.Color.dark_purple(),
        )
        
        for msg_id_str, data in sorted(all_suggestions.items(), reverse=True):
            if data.get("guild_id") != ctx.guild.id:
                continue
            
            status = data.get("status", "pending")
            statuses = await self.config.guild(ctx.guild).statuses()
            status_info = statuses.get(status, {"emoji": "🟡", "name": "Pending"})
            
            upvotes = len(data.get("voters_up", []))
            downvotes = len(data.get("voters_down", []))
            
            embed.add_field(
                name=f"{status_info['emoji']} Suggestion #{msg_id_str}",
                value=f"{data.get('content', 'Unknown')[:100]}...\n👍 {upvotes} | 👎 {downvotes}",
                inline=False,
            )
        
        await ctx.send(embed=embed)

    async def _create_suggestion(self, ctx: commands.Context, suggestion: str):
        """Create a suggestion message."""
        settings = await self.config.guild(ctx.guild).all()
        if not settings.get("enabled", False):
            return await ctx.send("Suggestion system is not enabled on this server!")
        
        channel_id = settings.get("suggestion_channel")
        if not channel_id:
            return await ctx.send("No suggestion channel is set! Use `!suggestion channel #channel` to set one.")
        
        channel = ctx.guild.get_channel(channel_id)
        if not channel:
            return await ctx.send("Suggestion channel not found!")
        
        # Check cooldown
        user_settings = await self.config.user(ctx.author).all()
        last_sugg = user_settings.get("last_suggestion", 0)
        cooldown = settings.get("cooldown", 3600)
        if time.time() - last_sugg < cooldown and not ctx.author.guild_permissions.manage_guild:
            time_left = cooldown - (time.time() - last_sugg)
            return await ctx.send(f"You need to wait {int(time_left)} seconds before submitting another suggestion!")
        
        # Check min length
        min_length = settings.get("min_length", 10)
        if len(suggestion) < min_length:
            return await ctx.send(f"Suggestion must be at least {min_length} characters!")
        
        up_emoji = settings.get("up_emoji", "👍")
        down_emoji = settings.get("down_emoji", "👎")
        
        color = settings.get("color", "#50C878")
        embed_color = discord.Color.from_str(color)
        
        embed = discord.Embed(
            title="💡 New Suggestion",
            description=suggestion,
            color=embed_color,
            timestamp=datetime.now(timezone.utc),
        )
        
        author = settings.get("show_author", True)
        if not settings.get("anonymous", False) and author:
            embed.set_author(
                name=ctx.author.display_name,
                icon_url=ctx.author.display_avatar.url,
            )
        
        embed.add_field(name="👤 Author", value=ctx.author.mention if author else "Anonymous", inline=True)
        embed.add_field(name="🟡 Status", value="Pending", inline=True)
        embed.add_field(name="👍 Upvotes", value="0", inline=True)
        embed.add_field(name="👎 Downvotes", value="0", inline=True)
        embed.set_footer(text=f"ID: Will be shown after creation")
        
        message = await channel.send(embed=embed)
        
        # Add reactions
        if settings.get("auto_react", True):
            await message.add_reaction(up_emoji)
            await message.add_reaction(down_emoji)
        
        # Update footer with message ID
        embed.set_footer(text=f"Suggestion ID: {message.id}")
        await message.edit(embed=embed)
        
        # Save suggestion data
        await self.config.custom("SUGGESTIONS", str(message.id)).set({
            "guild_id": ctx.guild.id,
            "channel_id": channel.id,
            "message_id": message.id,
            "author_id": ctx.author.id,
            "author_name": ctx.author.display_name,
            "content": suggestion,
            "status": "pending",
            "voters_up": [],
            "voters_down": [],
            "created_at": datetime.now(timezone.utc).isoformat(),
        })
        
        # Update user cooldown
        await self.config.user(ctx.author).last_suggestion.set(time.time())
        
        await ctx.send(f"✅ Suggestion created in {channel.mention}! Add your suggestion with 👍/{down_emoji}!")


import time
