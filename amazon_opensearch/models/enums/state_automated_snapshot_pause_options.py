from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAutomatedSnapshotPauseOptions(str, Enum):
    """The current state of the automated snapshot pause. Valid values are Active, Completed, Scheduled, and
    Disabled."""

    ACTIVE = "Active"
    COMPLETED = "Completed"
    SCHEDULED = "Scheduled"
    DISABLED = "Disabled"

    __str__ = str.__str__


StateAutomatedSnapshotPauseOptionsOrStr: TypeAlias = Annotated[
    StateAutomatedSnapshotPauseOptions | str, open_enum_validator(StateAutomatedSnapshotPauseOptions)
]
