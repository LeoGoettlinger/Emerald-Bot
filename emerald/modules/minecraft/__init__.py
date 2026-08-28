"""ULTIMATE module: minecraft - Minecraft server tools"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("minecraft", __file__)


class Minecraft(commands.Cog):
    """Merged module: minecraft
    
    Source cogs: aaa3a-cogs/minecraft, aaa3a-cogs/kofitracker
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Minecraft(bot))
