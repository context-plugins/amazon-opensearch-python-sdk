from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateIndexResponse(str, Enum):
    """The status of the index update operation."""

    CREATED = "CREATED"
    UPDATED = "UPDATED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusUpdateIndexResponseOrStr: TypeAlias = Annotated[
    StatusUpdateIndexResponse | str, open_enum_validator(StatusUpdateIndexResponse)
]
