from .alias import Alias
from emerald.core.bot import Emerald


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Alias(bot))
