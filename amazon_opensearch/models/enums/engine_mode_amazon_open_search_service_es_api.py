from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineModeAmazonOpenSearchServiceEsApi(str, Enum):
    """The engine mode for the domain."""

    GENERAL = "GENERAL"
    OPTIMIZED = "OPTIMIZED"

    __str__ = str.__str__


EngineModeAmazonOpenSearchServiceEsApiOrStr: TypeAlias = Annotated[
    EngineModeAmazonOpenSearchServiceEsApi | str, open_enum_validator(EngineModeAmazonOpenSearchServiceEsApi)
]
