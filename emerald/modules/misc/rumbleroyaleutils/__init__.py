import importlib
import sys

from emerald.core import errors

try:
    import AAA3A_utils
except ModuleNotFoundError:
    raise errors.ModuleLoadError(
        "The needed utils to run the module were not found. Please execute the command `[p]pipinstall git+https://github.com/AAA3A-AAA3A/AAA3A_utils.git`. A restart of the bot isn't necessary.",
    )
modules = sorted(
    [module for module in sys.modules if module.split(".")[0] == "AAA3A_utils"],
    reverse=True,
)
for module in modules:
    try:
        importlib.reload(sys.modules[module])
    except ModuleNotFoundError:
        pass
del AAA3A_utils
# import AAA3A_utils
# import json
# import os
# __version__ = AAA3A_utils.__version__
# with open(os.path.join(os.path.dirname(__file__), "utils_version.json"), mode="r") as f:
#     data = json.load(f)
# needed_utils_version = data["needed_utils_version"]
# if __version__ > needed_utils_version:
#     raise errors.ModuleLoadError(
#         "The needed utils to run the module has a higher version than the one supported by this version of the module. Please update the modules of the `AAA3A-modules` repo."
#     )
# elif __version__ < needed_utils_version:
#     raise errors.ModuleLoadError(
#         "The needed utils to run the module has a lower version than the one supported by this version of the module. Please execute the command `[p]pipinstall --upgrade git+https://github.com/AAA3A-AAA3A/AAA3A_utils.git`. A restart of the bot isn't necessary."
#     )

from emerald.core.bot import Emerald
from emerald.core.utils import get_end_user_data_statement

from .rumbleroyaleutils import RumbleRoyaleUtils

__red_end_user_data_statement__ = get_end_user_data_statement(file=__file__)


async def setup(bot: Emerald) -> None:
    module = RumbleRoyaleUtils(bot)
    await bot.add_module(module)
