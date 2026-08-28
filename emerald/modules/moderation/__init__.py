"""ULTIMATE module: moderation - Ban, kick, mute, warn, filter, automod, modlog, reports"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("moderation", __file__)


class Moderation(commands.Cog):
    """Merged module: moderation
    
    Source cogs: red-discordbot/redbot/cogs/mod, red-discordbot/redbot/cogs/modlog, red-discordbot/redbot/cogs/mutes, red-discordbot/redbot/cogs/warnings, red-discordbot/redbot/cogs/filter, red-discordbot/redbot/cogs/reports, trusty-cogs/automod, aaa3a-cogs/antinuke, aaa3a-cogs/security, aaa3a-cogs/simplesanction, aaa3a-cogs/onlyallow, vex-cogs/cmdlog, vex-cogs/caseinsensitive, phen-cogs/banchart, phen-cogs/antihonde
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Moderation(bot))
