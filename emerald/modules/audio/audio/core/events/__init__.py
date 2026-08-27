from red_commons.logging import getLogger

from ..module_utils import CompositeMetaClass
from .module import AudioEvents
from .dpy import DpyEvents
from .lavalink import LavalinkEvents
from .red import RedEvents

log = getLogger("emerald.modules.Audio.module.Events")


class Events(AudioEvents, DpyEvents, LavalinkEvents, RedEvents, metaclass=CompositeMetaClass):
    """Class joining all event subclasses"""
