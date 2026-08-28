from emerald.core.bot import Emerald

from .core import Audio


async def setup(bot: Emerald) -> None:
    cog = Audio(bot)
    await bot.add_cog(cog)
    cog.start_up_task()
