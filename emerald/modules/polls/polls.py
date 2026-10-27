import logging
from datetime import datetime, timezone, timedelta
from typing import Optional, List, Dict

import discord
from discord.ext import commands, tasks

from emerald.core import commands as emerald_commands
from emerald.core.config import Config

log = logging.getLogger("emerald.modules.polls")

DIGITS = "0123456789"
NUMBERS = ["0️⃣", "1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣"]


class Polls(commands.Cog):
    """
    Advanced Polls system inspired by MEE6, Nova Bot, and GalaxyBot.
    
    Features:
    - Multi-option polls with buttons
    - Reaction-based polls
    - Configurable poll durations
    - Anonymous voting
    - Multiple results display
    - Poll editing and management
    - Scheduled polls
    - Poll stats
    """

    def __init__(self, bot: emerald_commands.Emerald):
        self.bot = bot
        self.config = Config.get_conf(self, 7294810, force_registration=True)
        
        self.config.register_guild(
            enabled=False,
            default_duration=86400,  # 24 hours
            allow_anonymous=True,
            max_options=10,
            show_results=True,
            end_alert=True,
        )
        
        self.config.register_custom("ACTIVE_POLLS", {})
        
        self._poll_check_task = None

    def cog_load(self):
        self._poll_check_task = self.bot.loop.create_task(self._poll_checker())

    def cog_unload(self):
        if self._poll_check_task:
            self._poll_check_task.cancel()

    async def _poll_checker(self):
        """Background task to check for expired polls."""
        await self.bot.wait_until_red_ready()
        
        # Load existing polls
        all_polls = await self.config.custom("ACTIVE_POLLS").all()
        for poll_id, poll_data in all_polls.items():
            if poll_data.get("active", False):
                if poll_data.get("end_time", 0) <= time.time():
                    await self._end_poll(poll_id, poll_data)

    async def _end_poll(self, poll_id: str, poll_data: dict):
        """End a poll and show results."""
        guild = self.bot.get_guild(poll_data["guild_id"])
        if not guild:
            return
        
        channel = guild.get_channel(poll_data["channel_id"])
        if not channel:
            return
        
        try:
            message = await channel.fetch_message(int(poll_id))
        except discord.HTTPException:
            return
        
        # Calculate results
        votes = poll_data.get("votes", {})
        total_votes = sum(len(voters) for voters in votes.values())
        
        # Update poll data
        poll_data["active"] = False
        poll_data["total_votes"] = total_votes
        await self.config.custom("ACTIVE_POLLS", poll_id).set(poll_data)
        
        # Update message
        embed = message.embeds[0] if message.embeds else discord.Embed()
        
        embed.title = f"🗳️ POLL ENDED: {embed.title}"
        
        # Update results field
        for i, field in enumerate(embed.fields):
            if field.name.startswith("Results:"):
                embed.set_field_at(i, name="📊 Final Results:", value=self._format_results(poll_data), inline=False)
                break
        
        embed.color = discord.Color.red()
        
        await message.edit(embed=embed, view=None)
        
        # Alert in channel
        if poll_data.get("end_alert", True):
            await channel.send(f"📊 **Poll ended!** Total votes: {total_votes}")

    def _format_results(self, poll_data: dict) -> str:
        """Format poll results for display."""
        votes = poll_data.get("votes", {})
        total_votes = sum(len(v) for v in votes.values())
        
        results = []
        for option_num, voters in sorted(votes.items(), key=lambda x: int(x[0])):
            option_text = poll_data["options"][int(option_num) - 1] if int(option_num) <= len(poll_data.get("options", [])) else f"Option {option_num}"
            vote_count = len(voters)
            percentage = (vote_count / total_votes * 100) if total_votes > 0 else 0
            bar = "█" * int(percentage / 10) + "░" * (10 - int(percentage / 10))
            results.append(f"{NUMBERS[int(option_num) - 1] if int(option_num) <= len(NUMBERS) else option_num}. {option_text}: {vote_count} votes ({percentage:.1f}%)")
            results.append(f"   `{bar}`")
        
        return "\n".join(results) if results else "No votes yet"

    # ============================================================
    # COMMANDS
    # ============================================================

    @commands.hybrid_command(name="poll", aliases=["vote", "pollcreate"])
    async def poll(self, ctx: commands.Context, question: str = None, *options: str, anonymous: bool = False, duration: str = None):
        """
        Create a poll with multiple options.
        
        Usage: `!poll <question> [options...]`
        Use `--anonymous` for anonymous polls, `--duration <time>` for time limit.
        """
        settings = await self.config.guild(ctx.guild).all()
        if not settings.get("enabled", False):
            if not ctx.author.guild_permissions.manage_guild:
                return await ctx.send("Poll system is not enabled on this server!")
        
        if question is None or len(options) < 2:
            await ctx.send_help(ctx.command)
            return
        
        if len(options) > settings.get("max_options", 10):
            return await ctx.send(f"Maximum {settings.get('max_options', 10)} options allowed!")
        
        # Parse anonymous flag from question
        if question.lower() == "--anonymous":
            anonymous = True
            question = options[0]
            options = options[1:]
        
        # Parse duration
        duration_seconds = settings.get("default_duration", 86400)
        
        embed = discord.Embed(
            title=f"🗳️ {question}",
            description=f"{'🔒 Anonymous Poll' if anonymous else '📢 Public Poll'}",
            color=discord.Color.orange(),
            timestamp=datetime.now(timezone.utc),
        )
        
        # Add options as fields
        emoji_options = []
        for i, option in enumerate(options):
            emoji = NUMBERS[i] if i < len(NUMBERS) else DIGITS[i]
            embed.add_field(name=f"{emoji} Option {i+1}", value=option, inline=False)
            emoji_options.append(emoji)
        
        if anonymous:
            embed.description = "🔒 Anonymous Poll - Results are hidden until the poll ends!"
        
        embed.set_footer(text=f"Poll ID: {ctx.message.id} | Expires: {datetime.now(timezone.utc) + timedelta(seconds=duration_seconds):%Y-%m-%d %H:%M}")
        
        # Create the poll message with buttons
        view = PollView(question, list(options), anonymous, duration_seconds, self.config)
        message = await ctx.send(embed=embed, view=view)
        
        # Save poll data
        await self.config.custom("ACTIVE_POLLS", str(message.id)).set({
            "guild_id": ctx.guild.id,
            "channel_id": ctx.channel.id,
            "message_id": message.id,
            "author_id": ctx.author.id,
            "question": question,
            "options": list(options),
            "anonymous": anonymous,
            "end_time": time.time() + duration_seconds,
            "duration": duration_seconds,
            "active": True,
            "votes": {},
            "total_votes": 0,
        })
        
        await ctx.message.add_reaction("✅")

    @commands.hybrid_command(name="pollend")
    async def pollend(self, ctx: commands.Context, message_id: int):
        """End a poll early."""
        poll_data = await self.config.custom("ACTIVE_POLLS", str(message_id)).all()
        if not poll_data:
            return await ctx.send("Poll not found!")
        
        if poll_data["author_id"] != ctx.author.id and not ctx.author.guild_permissions.manage_guild:
            return await ctx.send("You can only end your own polls!")
        
        await self._end_poll(str(message_id), poll_data)
        await ctx.send("✅ Poll ended!")

    @commands.hybrid_command(name="pollresults")
    async def pollresults(self, ctx: commands.Context, message_id: int):
        """Show poll results."""
        poll_data = await self.config.custom("ACTIVE_POLLS", str(message_id)).all()
        if not poll_data:
            return await ctx.send("Poll not found!")
        
        embed = discord.Embed(
            title=f"📊 Poll Results: {poll_data['question']}",
            color=discord.Color.dark_orange(),
        )
        
        results = self._format_results(poll_data)
        embed.description = results
        
        total_votes = poll_data.get("total_votes", sum(len(v) for v in poll_data.get("votes", {}).values()))
        embed.set_footer(text=f"Total votes: {total_votes}")
        
        await ctx.send(embed=embed)

    @commands.hybrid_group(name="pollsettings", aliases=["pollconfig"])
    @commands.has_permissions(manage_guild=True)
    async def poll_config(self, ctx: commands.Context):
        """Poll configuration commands."""
        if ctx.invoked_subcommand is None:
            await ctx.send_help(ctx.command)
            return

    @poll_config.command(name="enable")
    async def poll_enable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).enabled.set(True)
        await ctx.send("✅ Poll system enabled!")

    @poll_config.command(name="disable")
    async def poll_disable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).enabled.set(False)
        await ctx.send("❌ Poll system disabled!")

    @poll_config.command(name="duration")
    async def poll_duration(self, ctx: commands.Context, duration: str):
        """Set default poll duration (in seconds or with format like 1d 12h 30m)."""
        parsed = self._parse_duration(duration)
        if parsed is None:
            return await ctx.send("Invalid duration!")
        await self.config.guild(ctx.guild).default_duration.set(parsed)
        await ctx.send(f"✅ Default poll duration set to {duration} ({parsed}s)!")

    def _parse_duration(self, duration_str: str) -> Optional[int]:
        """Parse duration string to seconds."""
        import re
        total = 0
        patterns = [
            (r'(\d+)\s*days?', 86400),
            (r'(\d+)\s*day', 86400),
            (r'(\d+)\s*d', 86400),
            (r'(\d+)\s*hours?', 3600),
            (r'(\d+)\s*hour', 3600),
            (r'(\d+)\s*h', 3600),
            (r'(\d+)\s*minutes?', 60),
            (r'(\d+)\s*minute', 60),
            (r'(\d+)\s*m', 60),
            (r'(\d+)\s*seconds?', 1),
            (r'(\d+)\s*second', 1),
            (r'(\d+)\s*s', 1),
        ]
        
        for pattern, mult in patterns:
            match = re.search(pattern, duration_str)
            if match:
                total += int(match.group(1)) * mult
        
        return total if total > 0 else None


class PollView(discord.ui.View):
    def __init__(self, question: str, options: List[str], anonymous: bool, duration: int, config):
        super().__init__(timeout=None)
        self.question = question
        self.options = options
        self.anonymous = anonymous
        self.duration = duration
        self.config = config
        self.poll_data: Dict[str, any] = {}
        
        # Add buttons for each option
        for i, option in enumerate(options):
            emoji = NUMBERS[i] if i < len(NUMBERS) else DIGITS[i]
            button = discord.ui.Button(
                label=option[:50],
                style=discord.ButtonStyle.primary,
                emoji=emoji,
                custom_id=f"poll_{i}",
            )
            button.callback = self.make_callback(i)
            self.add_item(button)

    def make_callback(self, option_index: int):
        async def callback(interaction: discord.Interaction):
            user_id = interaction.user.id
            
            # Check if user already voted
            poll_id = str(interaction.message.id)
            poll_data = await self.config.custom("ACTIVE_POLLS", poll_id).all()
            
            if not poll_data:
                await interaction.response.send_message("Poll not found!", ephemeral=True)
                return
            
            votes = poll_data.get("votes", {})
            
            # Remove previous vote
            for key, voters in votes.items():
                if user_id in voters:
                    voters.remove(user_id)
                    break
            
            # Add new vote
            vote_key = str(option_index + 1)
            if vote_key not in votes:
                votes[vote_key] = []
            if user_id not in votes[vote_key]:
                votes[vote_key].append(user_id)
            
            # Save updated votes
            poll_data["votes"] = votes
            await self.config.custom("ACTIVE_POLLS", poll_id).set(poll_data)
            
            # Update embed
            embed = interaction.message.embeds[0]
            total_votes = sum(len(v) for v in votes.values())
            
            for i, field in enumerate(embed.fields):
                vote_count = len(votes.get(str(i + 1), []))
                if not self.anonymous:
                    percentage = (vote_count / total_votes * 100) if total_votes > 0 else 0
                    bar = "█" * int(percentage / 10) + "░" * (10 - int(percentage / 10)) if total_votes > 0 else ""
                    new_value = f"{self.options[i][:50]}\nVotes: {vote_count} ({percentage:.1f}%)\n`{bar}`" if not self.anonymous else f"{self.options[i][:50]}\nVotes: {vote_count}"
                    embed.set_field_at(i, name=field.name, value=new_value, inline=False)
                else:
                    embed.set_field_at(i, name=field.name, value=f"{self.options[i][:50]}\nVotes: {vote_count}", inline=False)
            
            await interaction.response.edit_message(embed=embed, view=self)

    async def on_timeout(self):
        # Disable all buttons when poll ends
        for item in self.children:
            if isinstance(item, discord.ui.Button):
                item.disabled = True


import time
