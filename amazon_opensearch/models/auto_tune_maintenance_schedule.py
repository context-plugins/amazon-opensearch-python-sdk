from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .duration import Duration, DurationDict


class AutoTuneMaintenanceSchedule(SdkBaseModel):
    start_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartAt")
    """The Epoch timestamp at which the Auto-Tune maintenance schedule starts."""

    duration: Optional[Duration] = Field(default=UNSET, alias="Duration")
    cron_expression_for_recurrence: Optional[str] = Field(default=UNSET, alias="CronExpressionForRecurrence")
    """A cron expression for a recurring maintenance schedule during which Auto-Tune can deploy changes."""


class AutoTuneMaintenanceScheduleDict(TypedDict):
    start_at: NotRequired[RFC3339DateTime]
    duration: NotRequired[DurationDict]
    cron_expression_for_recurrence: NotRequired[str]
