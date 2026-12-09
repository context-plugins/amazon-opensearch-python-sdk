from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_automated_snapshot_pause_options import StateAutomatedSnapshotPauseOptionsOrStr


class AutomatedSnapshotPauseOptions(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Whether automated snapshot pause is enabled for the domain."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The timestamp at which the automated snapshot pause begins."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The timestamp at which the automated snapshot pause ends."""

    state: Optional[StateAutomatedSnapshotPauseOptionsOrStr] = Field(default=UNSET, alias="State")
    """The current state of the automated snapshot pause. Valid values are Active, Completed, Scheduled, and
    Disabled."""


class AutomatedSnapshotPauseOptionsDict(TypedDict):
    enabled: bool
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    state: NotRequired[StateAutomatedSnapshotPauseOptionsOrStr]
