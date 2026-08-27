from emerald.core.bot import Emerald

from .customcom import CustomCommands


async def setup(bot: Emerald) -> None:
    await bot.add_cog(CustomCommands(bot))
