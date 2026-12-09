from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeverityAmazonOpenSearchServiceEsApi(str, Enum):
    """The severity of the Auto-Tune action. Valid values are LOW, MEDIUM, and HIGH."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


SeverityAmazonOpenSearchServiceEsApiOrStr: TypeAlias = Annotated[
    SeverityAmazonOpenSearchServiceEsApi | str, open_enum_validator(SeverityAmazonOpenSearchServiceEsApi)
]
