"""ULTIMATE module: events - Event posters, giveaways, polls"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("events", __file__)


class Events(commands.Cog):
    """Merged module: events
    
    Source cogs: aaa3a-cogs/eventposter, aaa3a-cogs/adventcalendar, aaa3a-cogs/servsupporters, aaa3a-cogs/disurlvotestracker, aaa3a-cogs/buttonpoll, aaa3a-cogs/rolesbuttons, aaa3a-cogs/urlbuttons, aaa3a-cogs/commandsbuttons, trusty-cogs/badges, aaa3a-cogs/guildstats
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Events(bot))
