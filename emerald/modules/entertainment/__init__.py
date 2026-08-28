"""ULTIMATE module: entertainment - Games, economy, calculator, trivia, fun"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("entertainment", __file__)


class Entertainment(commands.Cog):
    """Merged module: entertainment
    
    Source cogs: red-discordbot/redbot/cogs/fun, red-discordbot/redbot/cogs/trivia, red-discordbot/redbot/cogs/economy, aaa3a-cogs/calculator, aaa3a-cogs/botsaysgame, aaa3a-cogs/fastclickgame, aaa3a-cogs/guessthecandygame, aaa3a-cogs/memorygame, aaa3a-cogs/blackteagame, aaa3a-cogs/acronymgame, aaa3a-cogs/wordlegame, aaa3a-cogs/rolloutgame, aaa3a-cogs/russianroulettegame, aaa3a-cogs/splitorstealgame, aaa3a-cogs/mafiagame, phen-cogs/connect4, phen-cogs/plaguegame, phen-cogs/typeracer, phen-cogs/ratings, phen-cogs/petpet, trusty-cogs/bingo, trusty-cogs/cah, trusty-cogs/crabrave, trusty-cogs/destiny, trusty-cogs/elements, trusty-cogs/hockey, trusty-cogs/tarot, vex-cogs/roleplay
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Entertainment(bot))
