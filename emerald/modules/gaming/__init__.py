"""ULTIMATE module: gaming - Game trackers, stats, integrations"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("gaming", __file__)


class Gaming(commands.Cog):
    """Merged module: gaming
    
    Source cogs: aaa3a-cogs/minecraft, aaa3a-cogs/karutadropleaderboard, aaa3a-cogs/disurlvotestracker, aaa3a-cogs/rumbleroyaleutils, aaa3a-cogs/rumblerotifier, trusty-cogs/runescape, trusty-cogs/destiny, trusty-cogs/hockey, phen-cogs/fivemstatus, vex-cogs/covidgraph, vex-cogs/googletrends, vex-cogs/stattrack
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Gaming(bot))
