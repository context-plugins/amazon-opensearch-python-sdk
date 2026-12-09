from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteIndexResponse(str, Enum):
    """The status of the index deletion operation."""

    CREATED = "CREATED"
    UPDATED = "UPDATED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusDeleteIndexResponseOrStr: TypeAlias = Annotated[
    StatusDeleteIndexResponse | str, open_enum_validator(StatusDeleteIndexResponse)
]
