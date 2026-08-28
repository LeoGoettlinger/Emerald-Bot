from emerald.core.bot import Emerald
from emerald.core.errors import CogLoadError


async def setup(bot: Emerald) -> None:
    raise CogLoadError(
        "This cog has been replaced by my `ghissues` cog. Please uninstall this cog and install "
        "that instead."
    )
