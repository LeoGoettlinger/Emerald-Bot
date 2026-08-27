from emerald.core.bot import Emerald

from .admin import Admin


async def setup(bot: Emerald) -> None:
    await bot.add_cog(Admin(bot))
