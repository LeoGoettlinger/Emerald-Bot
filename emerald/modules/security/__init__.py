"""ULTIMATE module: security - Anti-nuke, anti-raid, security"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("security", __file__)


class Security(commands.Cog):
    """Merged module: security
    
    Source cogs: aaa3a-cogs/antinuke, aaa3a-cogs/security, trusty-cogs/automod, aaa3a-cogs/simplesanction, aaa3a-cogs/onlyallow, aaa3a-cogs/permissionslocker, aaa3a-cogs/cmdlog, aaa3a-cogs/caseinsensitive, phen-cogs/antihonde, aaa3a-cogs/honeypot, aaa3a-cogs/altdentifier, aaa3a-cogs/ip
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(Security(bot))
