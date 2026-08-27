"""Package for Trivia cog."""
from emerald.core.bot import Emerald

from .trivia import *
from .session import *
from .log import *


async def setup(bot: Emerald) -> None:
    """Load Trivia."""
    await bot.add_cog(Trivia(bot))
