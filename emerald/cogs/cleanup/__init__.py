from .cleanup import Cleanup
from emerald.core.bot import Emerald


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Cleanup(bot))
