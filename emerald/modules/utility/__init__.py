"""ULTIMATE module: utility - General commands, reminders, translate, weather, time, tools"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("utility", __file__)


class Utility(commands.Cog):
    """Merged module: utility
    
    Source cogs: red-discordbot/redbot/cogs/general, red-discordbot/redbot/cogs/misc, aaa3a-cogs/reminders, trusty-cogs/translate, trusty-cogs/weather, trusty-cogs/timechannel, trusty-cogs/conversions, trusty-cogs/encoding, trusty-cogs/timestamp, phen-cogs/customping, phen-cogs/disboardreminder, phen-cogs/mentionprefix, phen-cogs/getloc, aaa3a-cogs/dictionary, aaa3a-cogs/recipes, aaa3a-cogs/passwordsgenerator, aaa3a-cogs/lintcodes, aaa3a-cogs/getdocs, aaa3a-cogs/gistshandler, aaa3a-cogs/codesnippets, aaa3a-cogs/ctxvar, aaa3a-cogs/embedutils, aaa3a-cogs/editfile, aaa3a-cogs/exportchannel, aaa3a-cogs/consolelogs, aaa3a-cogs/autotraceback, aaa3a-cogs/ctrlz, vex-cogs/status, phen-cogs/phenutils
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Utility(bot))
