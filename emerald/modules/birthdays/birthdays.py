import asyncio
import logging
from datetime import datetime, timezone, date, time as time_module
from typing import Optional, List, Dict

import discord
from discord.ext import commands, tasks

from emerald.core import commands as emerald_commands
from emerald.core.config import Config
from emerald.core.utils.chat_formatting import humanize_timedelta, pagify

log = logging.getLogger("emerald.modules.birthdays")


class Birthdays(commands.Cog):
    """
    Birthday system inspired by MEE6 and GalaxyBot.
    
    Features:
    - Birthday registration with date picker
    - Birthday announcements in a channel
    - Birthday role rewards
    - Birthday message templates
    - Multiple birthday time formats
    - Birthday leaderboard
    - Timezone support
    - Birthday reminder notifications
    """

    def __init__(self, bot: emerald_commands.Emerald):
        self.bot = bot
        self.config = Config.get_conf(self, 6938472, force_registration=True)
        
        self.config.register_guild(
            enabled=False,
            birthday_channel=None,
            birthday_message="🎉 Happy birthday, {user}! Today is your special day! 🎂",
            birthday_role=None,
            birthday_role_duration=86400,  # 24 hours
            show_birthday_list=True,
            allow_multiple_servers=False,
            timezone="UTC",
        )
        
        self.config.register_user(
            birthday=None,
            birthday_year=None,
        )
        
        self._birthday_check_task = None

    def cog_load(self):
        self._birthday_check_task = self.bot.loop.create_task(self._birthday_checker())

    def cog_unload(self):
        if self._birthday_check_task:
            self._birthday_check_task.cancel()

    async def _birthday_checker(self):
        """Background task to check for birthdays."""
        await self.bot.wait_until_red_ready()
        while True:
            now = datetime.now(timezone.utc)
            # Check every hour
            current_hour = now.hour
            for guild in self.bot.guilds:
                settings = await self.config.guild(guild).all()
                if not settings.get("enabled", False):
                    continue
                
                # Check timezone
                tz_name = settings.get("timezone", "UTC")
                
                all_users = await self.config.all_users()
                for user_id_str, user_data in all_users.items():
                    birthday = user_data.get("birthday")
                    if not birthday:
                        continue
                    
                    user_id = int(user_id_str)
                    member = guild.get_member(user_id)
                    if not member:
                        continue
                    
                    # Check if today is their birthday
                    try:
                        bday_month, bday_day = birthday.split("-")[1], birthday.split("-")[2]
                        current_month = now.strftime("%m")
                        current_day = now.strftime("%d")
                        
                        if bday_month == current_month and bday_day == current_day:
                            await self._send_birthday_wish(member, settings, user_data.get("birthday_year"))
                    except Exception:
                        pass
            
            # Sleep until next hour
            now = datetime.now(timezone.utc)
            next_hour = now.replace(minute=0, second=0, microsecond=0)
            next_hour = next_hour.replace(hour=(now.hour + 1) % 24)
            sleep_time = (next_hour - now).total_seconds()
            if sleep_time <= 0:
                sleep_time = 3600
            await asyncio.sleep(sleep_time)

    async def _send_birthday_wish(self, member: discord.Member, settings: dict, birth_year: Optional[int]):
        """Send birthday wish to a member."""
        guild = member.guild
        channel_id = settings.get("birthday_channel")
        if not channel_id:
            channel = guild.system_channel
        else:
            channel = guild.get_channel(channel_id)
        
        if not channel:
            return
        
        if not channel.permissions_for(guild.me).send_messages:
            return
        
        message_template = settings.get("birthday_message", "🎉 Happy birthday, {user}! Today is your special day! 🎂")
        
        age = None
        if birth_year:
            age = datetime.now(timezone.utc).year - int(birth_year)
        
        message = message_template.replace("{user}", member.mention)
        message = message.replace("{age}", str(age) if age else "N/A")
        message = message.replace("{username}", member.display_name)
        
        embed = discord.Embed(
            title="🎂 Happy Birthday!",
            description=message,
            color=discord.Color.red(),
            timestamp=datetime.now(timezone.utc),
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        
        if age:
            embed.add_field(name="Age", value=f"{age} years old today!", inline=True)
        
        # Add birthday role
        role_id = settings.get("birthday_role")
        if role_id:
            role = guild.get_role(role_id)
            if role:
                try:
                    await member.add_roles(role, reason="Birthday role")
                    embed.add_field(name="Role", value=f"You've received the {role.name} role!", inline=True)
                    
                    # Schedule role removal
                    duration = settings.get("birthday_role_duration", 86400)
                    self.bot.loop.create_task(self._remove_birthday_role(member, role, duration))
                except discord.HTTPException:
                    pass
        
        await channel.send(embed=embed)

    async def _remove_birthday_role(self, member: discord.Member, role: discord.Role, duration: int):
        """Remove birthday role after duration."""
        await asyncio.sleep(duration)
        try:
            if member in role.members:
                await member.remove_roles(role, reason="Birthday role expired")
        except discord.HTTPException:
            pass

    # ============================================================
    # COMMANDS
    # ============================================================

    @commands.hybrid_command(name="birthday", aliases=["bday", "cake", "bdayset"])
    async def birthday(self, ctx: commands.Context, *, date_str: str = None):
        """
        Set your birthday or view birthday commands.
        
        Usage: `!birthday <MMDD> [YYYY]` (e.g., `!birthday 0615 1990`)
        """
        if date_str is None:
            await ctx.send_help(ctx.command)
            return
        
        parsed_date = self._parse_date(date_str)
        if not parsed_date:
            return await ctx.send("Invalid date format! Use `MM-DD` or `MMDD` or `MM-DD-YYYY` (e.g., `06-15` or `0615` or `06-15-1990`)")
        
        month, day, year = parsed_date
        
        if month < 1 or month > 12 or day < 1 or day > 31:
            return await ctx.send("Invalid date! Month must be 1-12 and day must be 1-31.")
        
        birthday_str = f"0000-{month:02d}-{day:02d}"
        birthday_year = year if year else None
        
        await self.config.user(ctx.author).birthday.set(birthday_str)
        await self.config.user(ctx.author).birthday_year.set(birthday_year)
        
        date_display = f"{month:02d}/{day:02d}"
        if year:
            date_display += f"/{year}"
        
        embed = discord.Embed(
            title="🎂 Birthday Set!",
            description=f"Your birthday has been set to **{date_display}**!",
            color=discord.Color.red(),
        )
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="birthdaylist", aliases=["bdaylist", "birthdays"])
    async def birthday_list(self, ctx: commands.Context):
        """List upcoming birthdays."""
        settings = await self.config.guild(ctx.guild).all()
        if not settings.get("enabled", False):
            return await ctx.send("Birthday system is not enabled on this server!")
        
        now = date.today()
        upcoming = []
        
        all_users = await self.config.all_users()
        for user_id_str, user_data in all_users.items():
            birthday = user_data.get("birthday")
            if not birthday:
                continue
            
            try:
                bday_month = int(birthday.split("-")[1])
                bday_day = int(birthday.split("-")[2])
                
                # Check if member is in this guild
                user_id = int(user_id_str)
                member = ctx.guild.get_member(user_id)
                if not member:
                    continue
                
                # Calculate days until birthday
                bday_this_year = date(now.year, bday_month, bday_day)
                if bday_this_year < now:
                    bday_this_year = date(now.year + 1, bday_month, bday_day)
                
                days_until = (bday_this_year - now).days
                upcoming.append((days_until, member, bday_month, bday_day))
            except Exception:
                continue
        
        # Sort by days until birthday
        upcoming.sort(key=lambda x: x[0])
        upcoming = upcoming[:10]
        
        if not upcoming:
            return await ctx.send("No birthdays found in this server!")
        
        embed = discord.Embed(
            title="🎂 Upcoming Birthdays",
            color=discord.Color.red(),
        )
        
        for days_until, member, month, day in upcoming:
            embed.add_field(
                name=f"{days_until} day(s) - {month:02d}/{day:02d}",
                value=member.display_name,
                inline=False,
            )
        
        await ctx.send(embed=embed)

    @commands.hybrid_group(name="birthdays", aliases=["bdayconfig", "bdaysettings"])
    @commands.has_permissions(manage_guild=True)
    async def birthday_config(self, ctx: commands.Context):
        """Birthday system configuration."""
        if ctx.invoked_subcommand is None:
            await ctx.send_help(ctx.command)
            return

    @birthday_config.command(name="enable")
    async def bday_enable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).enabled.set(True)
        await ctx.send("✅ Birthday system enabled!")

    @birthday_config.command(name="disable")
    async def bday_disable(self, ctx: commands.Context):
        await self.config.guild(ctx.guild).enabled.set(False)
        await ctx.send("❌ Birthday system disabled!")

    @birthday_config.command(name="channel")
    async def bday_channel(self, ctx: commands.Context, channel: discord.TextChannel = None):
        if channel is None:
            await self.config.guild(ctx.guild).birthday_channel.set(None)
            await ctx.send("✅ Birthday channel cleared!")
        else:
            await self.config.guild(ctx.guild).birthday_channel.set(channel.id)
            await ctx.send(f"✅ Birthday channel set to {channel.mention}!")

    @birthday_config.command(name="message")
    async def bday_message(self, ctx: commands.Context, *, message: str):
        """Set birthday message template.
        Variables: {user}, {age}, {username}
        """
        await self.config.guild(ctx.guild).birthday_message.set(message)
        await ctx.send("✅ Birthday message template set!")

    @birthday_config.command(name="role")
    async def bday_role(self, ctx: commands.Context, role: discord.Role = None):
        if role is None:
            await self.config.guild(ctx.guild).birthday_role.set(None)
            await ctx.send("✅ Birthday role cleared!")
        else:
            await self.config.guild(ctx.guild).birthday_role.set(role.id)
            await ctx.send(f"✅ Birthday role set to {role.mention}!")

    @birthday_config.command(name="role_duration", aliases=["roleduration"])
    async def bday_role_duration(self, ctx: commands.Context, hours: int):
        """Set how long the birthday role lasts."""
        await self.config.guild(ctx.guild).birthday_role_duration.set(hours * 3600)
        await ctx.send(f"✅ Birthday role duration set to {hours} hours!")

    def _parse_date(self, date_str: str) -> Optional[tuple]:
        """Parse date string to (month, day, year) tuple."""
        import re
        
        # Clean input
        date_str = date_str.strip()
        
        # Match MM-DD, MMDD, or MM-DD-YYYY
        patterns = [
            (r'(\d{1,2})-(\d{1,2})-(\d{4})', True),   # MM-DD-YYYY
            (r'(\d{1,2})/(\d{1,2})/(\d{4})', True),   # MM/DD/YYYY
            (r'(\d{1,2})-(\d{1,2})', False),           # MM-DD
            (r'(\d{1,2})/(\d{1,2})', False),           # MM/DD
            (r'(\d{2})(\d{2})', False),                 # MMDD
        ]
        
        for pattern, has_year in patterns:
            match = re.match(pattern, date_str)
            if match:
                month = int(match.group(1))
                day = int(match.group(2))
                year = int(match.group(3)) if has_year and len(match.groups()) >= 3 else None
                return (month, day, year)
        
        return None
