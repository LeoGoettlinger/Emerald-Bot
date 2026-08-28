import contextlib
import importlib
import json
from pathlib import Path

from emerald.core import VersionInfo
from emerald.core.bot import Emerald

from . import vexutils
from .autoping import AutoPing
from .vexutils.meta import out_of_date_check

with open(Path(__file__).parent / "info.json") as fp:
    __red_end_user_data_statement__ = json.load(fp)["end_user_data_statement"]


async def setup(bot: Emerald):
    cog = AutoPing(bot)
    await out_of_date_check("autoping", cog.__version__)
    await bot.add_cog(cog)
