from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentState(str, Enum):
    """The current state of the natural language query generation feature, indicating completion, in progress, or
    failure."""

    NOT_ENABLED = "NOT_ENABLED"
    ENABLE_COMPLETE = "ENABLE_COMPLETE"
    ENABLE_IN_PROGRESS = "ENABLE_IN_PROGRESS"
    ENABLE_FAILED = "ENABLE_FAILED"
    DISABLE_COMPLETE = "DISABLE_COMPLETE"
    DISABLE_IN_PROGRESS = "DISABLE_IN_PROGRESS"
    DISABLE_FAILED = "DISABLE_FAILED"

    __str__ = str.__str__


CurrentStateOrStr: TypeAlias = Annotated[CurrentState | str, open_enum_validator(CurrentState)]
