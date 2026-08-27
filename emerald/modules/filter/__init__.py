from .filter import Filter
from emerald.core.bot import Emerald


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Filter(bot))
