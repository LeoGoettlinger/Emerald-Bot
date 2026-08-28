from emerald.core.bot import Emerald
from .mutes import Mutes


async def setup(bot: Emerald) -> None:
    cog = Mutes(bot)
    await bot.add_cog(cog)
    cog.create_init_task()
