from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTrafficSplitOptions(str, Enum):
    """The status of the traffic shift."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"

    __str__ = str.__str__


StatusTrafficSplitOptionsOrStr: TypeAlias = Annotated[
    StatusTrafficSplitOptions | str, open_enum_validator(StatusTrafficSplitOptions)
]
