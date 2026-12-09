from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineModeOpensearchDomain202111Request(str, Enum):
    """The engine mode for the domain. For valid values and requirements, see EngineMode."""

    GENERAL = "GENERAL"
    OPTIMIZED = "OPTIMIZED"

    __str__ = str.__str__


EngineModeOpensearchDomain202111RequestOrStr: TypeAlias = Annotated[
    EngineModeOpensearchDomain202111Request | str, open_enum_validator(EngineModeOpensearchDomain202111Request)
]
