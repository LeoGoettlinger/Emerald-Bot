from emerald.core.bot import Emerald
from .modlog import ModLog


async def setup(bot: Emerald) -> None:
    await bot.add_cog(ModLog(bot))
