"""ULTIMATE module: media - Images, streams, starboard, audio, links"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("media", __file__)


class Media(commands.Cog):
    """Merged module: media
    
    Source cogs: red-discordbot/redbot/cogs/image, red-discordbot/redbot/cogs/streams, red-discordbot/redbot/cogs/starboard, phen-cogs/linkquoter, red-discordbot/redbot/cogs/audio, trusty-cogs/imagemaker, trusty-cogs/imgflip, trusty-cogs/apngfilter, trusty-cogs/addimage, trusty-cogs/reddit, trusty-cogs/tweets, trusty-cogs/spotify, trusty-cogs/twitch, trusty-cogs/nasa, aaa3a-cogs/draw, aaa3a-cogs/emojimixup, aaa3a-cogs/eventposter, phen-cogs/pfpimgen, phen-cogs/webhook, vex-cogs/autoping
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Media(bot))
