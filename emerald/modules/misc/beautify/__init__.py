import contextlib
import importlib
import json
from pathlib import Path

from emerald.core import VersionInfo
from emerald.core.bot import Red

from emerald.core import vexutils
from .beautify import Beautify
from .vexutils.meta import out_of_date_check

with open(Path(__file__).parent / "info.json") as fp:
    __red_end_user_data_statement__ = json.load(fp)["end_user_data_statement"]


async def setup(bot: Red):
    module = Beautify(bot)
    await out_of_date_check("beautify", module.__version__)
    await bot.add_module(module)
