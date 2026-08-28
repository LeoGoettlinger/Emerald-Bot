"""ULTIMATE module: developer_tools - Dev commands, eval, debug"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("developer_tools", __file__)


class DeveloperTools(commands.Cog):
    """Merged module: developer_tools
    
    Source cogs: red-discordbot/redbot/cogs/dev, aaa3a-cogs/dev, aaa3a-cogs/devutils, aaa3a-cogs/consolelogs, aaa3a-cogs/autotraceback, aaa3a-cogs/ctrlz, aaa3a-cogs/ctxvar, aaa3a-cogs/editfile, aaa3a-cogs/gistshandler, aaa3a-cogs/codesnippets, aaa3a-cogs/lintcodes, aaa3a-cogs/runcode, aaa3a-cogs/sudo, aaa3a-cogs/embedutils, aaa3a-cogs/getdocs, aaa3a-cogs/discordedit, aaa3a-cogs/discordmodals, aaa3a-cogs/discordsearch, aaa3a-cogs/commandsbuttons, aaa3a-cogs/urlbuttons, aaa3a-cogs/dropdownstexts, aaa3a-cogs/rolesbuttons
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(DeveloperTools(bot))
