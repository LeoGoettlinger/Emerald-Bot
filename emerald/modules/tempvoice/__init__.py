from emerald.core.bot import Emerald
from .tempvoice import TempVoice


async def setup(bot: Emerald) -> None:
    await bot.add_cog(TempVoice(bot))
