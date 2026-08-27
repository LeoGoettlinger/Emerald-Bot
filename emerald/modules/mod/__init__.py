from emerald.core.bot import Emerald
from .mod import Mod


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Mod(bot))
