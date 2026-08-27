from emerald.core.bot import Emerald
from .economy import Economy


async def setup(bot: Emerald) -> None:
    await bot.add_module(Economy(bot))
