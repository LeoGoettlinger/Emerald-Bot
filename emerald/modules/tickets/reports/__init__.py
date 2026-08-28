from emerald.core.bot import Emerald
from .reports import Reports


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Reports(bot))
