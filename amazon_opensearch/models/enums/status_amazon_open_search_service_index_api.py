from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonOpenSearchServiceIndexApi(str, Enum):
    """The status of the index creation operation."""

    CREATED = "CREATED"
    UPDATED = "UPDATED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusAmazonOpenSearchServiceIndexApiOrStr: TypeAlias = Annotated[
    StatusAmazonOpenSearchServiceIndexApi | str, open_enum_validator(StatusAmazonOpenSearchServiceIndexApi)
]
