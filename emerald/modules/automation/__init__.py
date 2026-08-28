"""ULTIMATE module: automation - Auto-responses, reactions, buttons"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("automation", __file__)


class Automation(commands.Cog):
    """Merged module: automation
    
    Source cogs: red-discordbot/redbot/cogs/customcom, aaa3a-cogs/reacttocommand, aaa3a-cogs/reminders, aaa3a-cogs/onlyallow, aaa3a-cogs/commandsbuttons, aaa3a-cogs/urlbuttons, aaa3a-cogs/rolesbuttons, aaa3a-cogs/dropdownstexts, aaa3a-cogs/personalreact, aaa3a-cogs/lastmentions, phen-cogs/reacttocommand, phen-cogs/linkquoter, trusty-cogs/retrigger
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Automation(bot))
