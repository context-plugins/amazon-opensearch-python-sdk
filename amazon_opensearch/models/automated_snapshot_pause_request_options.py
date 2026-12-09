from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AutomatedSnapshotPauseRequestOptions(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Whether to enable or disable automated snapshot pause for the domain."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The timestamp at which the automated snapshot pause should begin."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The timestamp at which the automated snapshot pause should end. The maximum allowed duration between StartTime
    and EndTime is 3 days."""


class AutomatedSnapshotPauseRequestOptionsDict(TypedDict):
    enabled: bool
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
