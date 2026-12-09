from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAutoTuneStatus(str, Enum):
    """The current state of Auto-Tune on the domain."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    ENABLE_IN_PROGRESS = "ENABLE_IN_PROGRESS"
    DISABLE_IN_PROGRESS = "DISABLE_IN_PROGRESS"
    DISABLED_AND_ROLLBACK_SCHEDULED = "DISABLED_AND_ROLLBACK_SCHEDULED"
    DISABLED_AND_ROLLBACK_IN_PROGRESS = "DISABLED_AND_ROLLBACK_IN_PROGRESS"
    DISABLED_AND_ROLLBACK_COMPLETE = "DISABLED_AND_ROLLBACK_COMPLETE"
    DISABLED_AND_ROLLBACK_ERROR = "DISABLED_AND_ROLLBACK_ERROR"
    ERROR = "ERROR"

    __str__ = str.__str__


StateAutoTuneStatusOrStr: TypeAlias = Annotated[StateAutoTuneStatus | str, open_enum_validator(StateAutoTuneStatus)]
