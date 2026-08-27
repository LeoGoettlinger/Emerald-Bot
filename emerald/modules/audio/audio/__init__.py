from emerald.core.bot import Red

from .core import Audio


async def setup(bot: Red) -> None:
    module = Audio(bot)
    await bot.add_module(module)
    module.start_up_task()
