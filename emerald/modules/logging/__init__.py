"""ULTIMATE module: logging - Audit, logs, tracebacks"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("logging", __file__)


class Logging(commands.Cog):
    """Merged module: logging
    
    Source cogs: red-discordbot/redbot/cogs/modlog, aaa3a-cogs/consolelogs, aaa3a-cogs/autotraceback, aaa3a-cogs/ctrlz, aaa3a-cogs/exportchannel, aaa3a-cogs/cmdlog, aaa3a-cogs/caseinsensitive, trusty-cogs/extendedmodlog
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Logging(bot))
