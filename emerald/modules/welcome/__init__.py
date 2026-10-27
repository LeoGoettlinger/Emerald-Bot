from emerald.core.bot import Emerald
from .welcome import Welcome


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Welcome(bot))
