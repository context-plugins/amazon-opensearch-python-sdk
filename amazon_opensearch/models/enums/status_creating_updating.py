from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreatingUpdating(str, Enum):
    """The current status of the pipeline."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    STARTING = "STARTING"
    START_FAILED = "START_FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusCreatingUpdatingOrStr: TypeAlias = Annotated[
    StatusCreatingUpdating | str, open_enum_validator(StatusCreatingUpdating)
]
