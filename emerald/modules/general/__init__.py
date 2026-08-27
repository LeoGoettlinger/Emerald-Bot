from emerald.core.bot import Emerald

from .general import General


async def setup(bot: Emerald) -> None:
    await bot.add_cog(General(bot))
