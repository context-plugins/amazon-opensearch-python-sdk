from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_tune_maintenance_schedule import AutoTuneMaintenanceSchedule, AutoTuneMaintenanceScheduleDict
from .enums.desired_state_auto_tune_options_input import DesiredStateAutoTuneOptionsInputOrStr


class AutoTuneOptionsInput(SdkBaseModel):
    desired_state: Optional[DesiredStateAutoTuneOptionsInputOrStr] = Field(default=UNSET, alias="DesiredState")
    """Whether Auto-Tune is enabled or disabled."""

    maintenance_schedules: Optional[list[AutoTuneMaintenanceSchedule]] = Field(
        default=UNSET, alias="MaintenanceSchedules"
    )
    """A list of maintenance schedules during which Auto-Tune can deploy changes. Maintenance windows are deprecated and
    have been replaced with off-peak windows."""

    use_off_peak_window: Optional[bool] = Field(default=UNSET, alias="UseOffPeakWindow")
    """Whether to schedule Auto-Tune optimizations that require blue/green deployments during the domain's configured
    daily off-peak window."""


class AutoTuneOptionsInputDict(TypedDict):
    desired_state: NotRequired[DesiredStateAutoTuneOptionsInputOrStr]
    maintenance_schedules: NotRequired[list[AutoTuneMaintenanceScheduleDict]]
    use_off_peak_window: NotRequired[bool]
