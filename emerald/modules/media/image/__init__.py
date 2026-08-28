from emerald.core.bot import Emerald

from .image import Image


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Image(bot))
