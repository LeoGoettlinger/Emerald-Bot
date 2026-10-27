from emerald.core.bot import Emerald
from .afk import AFK


async def setup(bot: Emerald) -> None:
    await bot.add_cog(AFK(bot))
