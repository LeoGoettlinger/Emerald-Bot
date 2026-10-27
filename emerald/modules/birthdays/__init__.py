from emerald.core.bot import Emerald
from .birthdays import Birthdays


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Birthdays(bot))
