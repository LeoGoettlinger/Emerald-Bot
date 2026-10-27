from emerald.core.bot import Emerald
from .giveaways import Giveaways


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Giveaways(bot))
