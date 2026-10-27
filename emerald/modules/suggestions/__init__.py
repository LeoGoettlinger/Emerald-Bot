from emerald.core.bot import Emerald
from .suggestions import Suggestions


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Suggestions(bot))
