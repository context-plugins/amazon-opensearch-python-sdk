from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptionsEngineModeStatus(str, Enum):
    """The engine mode configured for the domain."""

    GENERAL = "GENERAL"
    OPTIMIZED = "OPTIMIZED"

    __str__ = str.__str__


OptionsEngineModeStatusOrStr: TypeAlias = Annotated[
    OptionsEngineModeStatus | str, open_enum_validator(OptionsEngineModeStatus)
]
