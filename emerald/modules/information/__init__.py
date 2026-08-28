"""ULTIMATE module: information - Info commands, lookup, search"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("information", __file__)


class Information(commands.Cog):
    """Merged module: information
    
    Source cogs: red-discordbot/redbot/cogs/general, aaa3a-cogs/dictionary, aaa3a-cogs/getloc, aaa3a-cogs/discordsearch, aaa3a-cogs/seen, aaa3a-cogs/snipe, aaa3a-cogs/lastmentions, phen-cogs/linkquoter, trusty-cogs/citation, vex-cogs/status, aaa3a-cogs/ip, aaa3a-cogs/reach, phen-cogs/embedutils
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Information(bot))
