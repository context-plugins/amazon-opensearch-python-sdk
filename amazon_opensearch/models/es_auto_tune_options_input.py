from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.desired_state_variant_upvjhq import DesiredStateVariantUpvjhqOrStr
from .es_auto_tune_maintenance_schedule import EsAutoTuneMaintenanceSchedule, EsAutoTuneMaintenanceScheduleDict


class EsAutoTuneOptionsInput(SdkBaseModel):
    desired_state: Optional[DesiredStateVariantUpvjhqOrStr] = Field(default=UNSET, alias="DesiredState")
    """Specifies the Auto-Tune desired state. Valid values are ENABLED, DISABLED."""

    maintenance_schedules: Optional[list[EsAutoTuneMaintenanceSchedule]] = Field(
        default=UNSET, alias="MaintenanceSchedules"
    )
    """Specifies list of maitenance schedules. See the Developer Guide for more information."""


class EsAutoTuneOptionsInputDict(TypedDict):
    desired_state: NotRequired[DesiredStateVariantUpvjhqOrStr]
    maintenance_schedules: NotRequired[list[EsAutoTuneMaintenanceScheduleDict]]
