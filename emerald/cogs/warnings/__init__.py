from emerald.core.bot import Emerald

from .warnings import Warnings


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Warnings(bot))
