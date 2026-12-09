from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UseCaseAmazonOpenSearchServiceEsApi(str, Enum):
    """The primary use case for the domain."""

    SEARCH = "SEARCH"
    VECTOR = "VECTOR"
    OBSERVABILITY = "OBSERVABILITY"
    MIXED = "MIXED"

    __str__ = str.__str__


UseCaseAmazonOpenSearchServiceEsApiOrStr: TypeAlias = Annotated[
    UseCaseAmazonOpenSearchServiceEsApi | str, open_enum_validator(UseCaseAmazonOpenSearchServiceEsApi)
]
