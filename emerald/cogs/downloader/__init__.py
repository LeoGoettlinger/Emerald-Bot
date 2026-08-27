from emerald.core.bot import Emerald

from .downloader import Downloader


async def setup(bot: Emerald) -> None:
    cog = Downloader(bot)
    await bot.add_cog(cog)
