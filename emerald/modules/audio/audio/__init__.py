from emerald.core.bot import Emerald

from .core import Audio


async def setup(bot: Emerald) -> None:
    module = Audio(bot)
    await bot.add_module(module)
    module.start_up_task()
