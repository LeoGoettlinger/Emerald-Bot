from emerald.core.bot import Emerald
from .starboard import Starboard


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Starboard(bot))
