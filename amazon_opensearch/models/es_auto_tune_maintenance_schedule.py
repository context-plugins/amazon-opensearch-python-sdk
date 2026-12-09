from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .es_duration import EsDuration, EsDurationDict


class EsAutoTuneMaintenanceSchedule(SdkBaseModel):
    start_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartAt")
    """Specifies timestamp at which Auto-Tune maintenance schedule start."""

    duration: Optional[EsDuration] = Field(default=UNSET, alias="Duration")
    cron_expression_for_recurrence: Optional[str] = Field(default=UNSET, alias="CronExpressionForRecurrence")
    """Specifies cron expression for a recurring maintenance schedule. See the Developer Guide for more information."""


class EsAutoTuneMaintenanceScheduleDict(TypedDict):
    start_at: NotRequired[RFC3339DateTime]
    duration: NotRequired[EsDurationDict]
    cron_expression_for_recurrence: NotRequired[str]
