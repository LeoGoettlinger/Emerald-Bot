from emerald.core.bot import Emerald
from .polls import Polls


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Polls(bot))
