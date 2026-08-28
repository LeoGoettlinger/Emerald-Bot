"""ULTIMATE module: integrations - External APIs, webhooks, embeds"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("integrations", __file__)


class Integrations(commands.Cog):
    """Merged module: integrations
    
    Source cogs: trusty-cogs/reddit, trusty-cogs/tweets, trusty-cogs/spotify, trusty-cogs/nasa, trusty-cogs/twitch, aaa3a-cogs/webhook, aaa3a-cogs/embedutils, aaa3a-cogs/discordedit, aaa3a-cogs/discordmodals, aaa3a-cogs/discordsearch, aaa3a-cogs/gistshandler, aaa3a-cogs/getdocs, aaa3a-cogs/codesnippets, phen-cogs/pfpimgen, phen-cogs/webhook, vex-cogs/github, vex-cogs/ghissues, vex-cogs/fivemstatus, aaa3a-cogs/minecraft
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Integrations(bot))
