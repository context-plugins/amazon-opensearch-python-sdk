from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineMode(str, Enum):
    """The engine mode for the domain. The engine mode can't be changed after the domain is created. For valid values,
    see EngineMode."""

    GENERAL = "GENERAL"
    OPTIMIZED = "OPTIMIZED"

    __str__ = str.__str__


EngineModeOrStr: TypeAlias = Annotated[EngineMode | str, open_enum_validator(EngineMode)]
