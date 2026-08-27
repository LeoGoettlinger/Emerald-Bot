"""The checks in this module run on every command."""
from __future__ import annotations

from typing import Optional

from . import commands
from ._cog_manager import SYSTEM_MODULES


def init_global_checks(bot):
    @bot.check_once
    async def check_message_is_eligible_as_command(ctx: commands.Context) -> bool:
        if ctx.interaction is not None:
            return True
        return await ctx.bot.message_eligible_as_command(ctx.message)

    @bot.check
    async def slash_only_guilds(ctx: commands.Context) -> bool:
        if ctx.guild is None:
            return True
        if ctx.interaction is not None:
            return True
        return False

    @bot.check
    async def dm_admin_only(ctx: commands.Context) -> bool:
        if ctx.guild is not None:
            return True
        if ctx.interaction is not None:
            return True
        return await ctx.bot.is_owner(ctx.author)

    @bot.check
    async def module_enabled_in_guild(ctx: commands.Context) -> bool:
        if ctx.guild is None:
            return True
        if ctx.interaction is not None:
            return True
        cog = getattr(ctx, "cog", None)
        if cog is None:
            return True
        module_name = getattr(cog, "_emerald_module_name", None)
        if module_name is None:
            return True
        if module_name in SYSTEM_MODULES:
            return True
        return not await ctx.bot._disabled_cog_cache.cog_disabled_in_guild(module_name, ctx.guild.id)
