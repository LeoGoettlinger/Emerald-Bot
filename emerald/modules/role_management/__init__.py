"""ULTIMATE module: role_management - Roles, buttons, temp roles"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("role_management", __file__)


class RoleManagement(commands.Cog):
    """Merged module: role_management
    
    Source cogs: aaa3a-cogs/rolesbuttons, aaa3a-cogs/temproles, aaa3a-cogs/memberprefix, trusty-cogs/roletools, phen-cogs/roleutils, phen-cogs/permissionslocker, aaa3a-cogs/viewpermissions
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(RoleManagement(bot))
