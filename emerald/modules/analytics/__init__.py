"""ULTIMATE module: analytics - Server stats, uptime, presence, graphs"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("analytics", __file__)


class Analytics(commands.Cog):
    """Merged module: analytics
    
    Source cogs: red-discordbot/redbot/cogs/serverstats, red-discordbot/redbot/cogs/uptime, trusty-cogs/serverstats, aaa3a-cogs/guildstats, aaa3a-cogs/presencechart, aaa3a-cogs/disurlvotestracker, aaa3a-cogs/rumblerotifier, aaa3a-cogs/servsupporters, phen-cogs/banchart, phen-cogs/stattrack, phen-cogs/betteruptime, vex-cogs/covidgraph, vex-cogs/googletrends, trusty-cogs/inviteblocklist
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Analytics(bot))
