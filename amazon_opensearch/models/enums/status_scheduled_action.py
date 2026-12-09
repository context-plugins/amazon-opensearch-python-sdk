from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusScheduledAction(str, Enum):
    """The current status of the scheduled action."""

    PENDING_UPDATE = "PENDING_UPDATE"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    COMPLETED = "COMPLETED"
    NOT_ELIGIBLE = "NOT_ELIGIBLE"
    ELIGIBLE = "ELIGIBLE"

    __str__ = str.__str__


StatusScheduledActionOrStr: TypeAlias = Annotated[
    StatusScheduledAction | str, open_enum_validator(StatusScheduledAction)
]
