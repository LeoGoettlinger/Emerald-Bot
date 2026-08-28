"""ULTIMATE module: communication - Translate, weather, time, ping"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("communication", __file__)


class Communication(commands.Cog):
    """Merged module: communication
    
    Source cogs: trusty-cogs/translate, trusty-cogs/weather, trusty-cogs/timechannel, phen-cogs/customping, phen-cogs/disboardreminder, phen-cogs/mentionprefix, phen-cogs/getloc, aaa3a-cogs/dictionary, aaa3a-cogs/getloc, aaa3a-cogs/reach, aaa3a-cogs/ip, vex-cogs/madtranslate
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Communication(bot))
