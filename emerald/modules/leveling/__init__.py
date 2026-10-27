from emerald.core.bot import Emerald
from .leveling import Leveling


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Leveling(bot))
