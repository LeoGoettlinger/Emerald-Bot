"""ULTIMATE module: support - Tickets, support, help"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("support", __file__)


class Support(commands.Cog):
    """Merged module: support
    
    Source cogs: red-discordbot/redbot/cogs/tickets, aaa3a-cogs/tickets, aaa3a-cogs/tickettool, red-discordbot/redbot/cogs/reports, aaa3a-cogs/cmdchannel
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Support(bot))
