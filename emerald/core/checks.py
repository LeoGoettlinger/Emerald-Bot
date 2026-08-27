from .commands import (
    bot_has_permissions,
    bot_in_a_guild,
    has_permissions,
    is_owner,
    guildowner,
    guildowner_or_permissions,
    admin,
    admin_or_permissions,
    mod,
    mod_or_permissions,
)
from .i18n import Translator

_ = Translator(__name__, __file__)


def is_owner_or_global_admin():
    """Check that allows bot owners anywhere, or GLOBAL_ADMIN_ID only in DMs."""
    from discord.ext.commands import check

    async def predicate(ctx):
        if await ctx.bot.is_owner(ctx.author):
            return True
        if ctx.guild is not None:
            return False
        global_admin_id = await ctx.bot._config.global_admin_id()
        if global_admin_id is None:
            return False
        return ctx.author.id == global_admin_id

    return check(predicate)


__all__ = [
    "bot_has_permissions",
    "bot_in_a_guild",
    "has_permissions",
    "is_owner",
    "is_owner_or_global_admin",
    "guildowner",
    "guildowner_or_permissions",
    "admin",
    "admin_or_permissions",
    "mod",
    "mod_or_permissions",
]
