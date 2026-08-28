"""ULTIMATE module: server_management - Server config, aliases, custom commands, permissions, cleanup, roles"""
from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from emerald.core import Config, i18n

_ = i18n.Translator("server_management", __file__)


class ServerManagement(commands.Cog):
    """Merged module: server_management
    
    Source cogs: red-discordbot/redbot/cogs/admin, red-discordbot/redbot/cogs/alias, red-discordbot/redbot/cogs/customcom, red-discordbot/redbot/cogs/permissions, red-discordbot/redbot/cogs/cleanup, trusty-cogs/roletools, aaa3a-cogs/rolesbuttons, aaa3a-cogs/cmdchannel, aaa3a-cogs/clearchannel, aaa3a-cogs/transferchannel, aaa3a-cogs/viewpermissions, aaa3a-cogs/memberprefix, phen-cogs/prefix, phen-cogs/roleutils, phen-cogs/permissionslocker, trusty-cogs/inviteblocklist
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    async def cog_load(self):
        await super().cog_load()
    
    async def cog_unload(self):
        await super().cog_unload()


async def setup(bot):
    await bot.add_cog(ServerManagement(bot))
