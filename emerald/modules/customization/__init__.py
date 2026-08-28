"""ULTIMATE module: customization - Embeds, images, UI, branding"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("customization", __file__)


class Customization(commands.Cog):
    """Merged module: customization
    
    Source cogs: aaa3a-cogs/embedutils, aaa3a-cogs/draw, aaa3a-cogs/emojimixup, aaa3a-cogs/eventposter, trusty-cogs/imagemaker, trusty-cogs/imgflip, trusty-cogs/apngfilter, trusty-cogs/addimage, trusty-cogs/hue, aaa3a-cogs/commandsbuttons, aaa3a-cogs/urlbuttons, aaa3a-cogs/rolesbuttons, aaa3a-cogs/dropdownstexts, aaa3a-cogs/editfile, aaa3a-cogs/ctxvar
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Customization(bot))
