"""ULTIMATE module: social - Compliments, insults, reactions, starboard"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("social", __file__)


class Social(commands.Cog):
    """Merged module: social
    
    Source cogs: trusty-cogs/compliment, trusty-cogs/insult, trusty-cogs/rekt, trusty-cogs/mock, aaa3a-cogs/personalreact, aaa3a-cogs/emojimixup, red-discordbot/redbot/cogs/starboard, phen-cogs/linkquoter, aaa3a-cogs/reacttocommand, trusty-cogs/retrigger
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Social(bot))
