import importlib
import json
from pathlib import Path

import discord
from emerald.core import VersionInfo
from emerald.core.bot import Emerald
from emerald.core.errors import CogLoadError

from .ghissues import GHIssues
from .vexutils.meta import out_of_date_check

with open(Path(__file__).parent / "info.json") as fp:
    __red_end_user_data_statement__ = json.load(fp)["end_user_data_statement"]


async def setup(bot: Emerald) -> None:
    cog = GHIssues(bot)
    await out_of_date_check("ghissues", cog.__version__)
    await bot.add_cog(cog)
