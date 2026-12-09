from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusOsisChangeProgressStage(str, Enum):
    """The current status of the stage that the change is in."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusOsisChangeProgressStageOrStr: TypeAlias = Annotated[
    StatusOsisChangeProgressStage | str, open_enum_validator(StatusOsisChangeProgressStage)
]
