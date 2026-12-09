from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineModeEsDomainConfig201511Request(str, Enum):
    """The engine mode for the domain. For valid values and requirements, see DomainEngineMode."""

    GENERAL = "GENERAL"
    OPTIMIZED = "OPTIMIZED"

    __str__ = str.__str__


EngineModeEsDomainConfig201511RequestOrStr: TypeAlias = Annotated[
    EngineModeEsDomainConfig201511Request | str, open_enum_validator(EngineModeEsDomainConfig201511Request)
]
