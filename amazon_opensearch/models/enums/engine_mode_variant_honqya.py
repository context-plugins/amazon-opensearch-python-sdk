from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineModeVariantHonqya(str, Enum):
    """The engine mode for the domain. For valid values and requirements, see DomainEngineMode."""

    GENERAL = "GENERAL"
    OPTIMIZED = "OPTIMIZED"

    __str__ = str.__str__


EngineModeVariantHonqyaOrStr: TypeAlias = Annotated[
    EngineModeVariantHonqya | str, open_enum_validator(EngineModeVariantHonqya)
]
