from emerald.core.bot import Emerald

from .streams import Streams


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Streams(bot))
