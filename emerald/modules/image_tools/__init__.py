"""ULTIMATE module: image_tools - Image manipulation"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("image_tools", __file__)


class ImageTools(commands.Cog):
    """Merged module: image_tools
    
    Source cogs: red-discordbot/redbot/cogs/image, trusty-cogs/imagemaker, trusty-cogs/imgflip, trusty-cogs/apngfilter, trusty-cogs/addimage, trusty-cogs/hue, aaa3a-cogs/draw, aaa3a-cogs/emojimixup, phen-cogs/pfpimgen
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(ImageTools(bot))
