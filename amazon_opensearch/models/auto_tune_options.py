from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_tune_maintenance_schedule import AutoTuneMaintenanceSchedule, AutoTuneMaintenanceScheduleDict
from .enums.desired_state_auto_tune_options import DesiredStateAutoTuneOptionsOrStr
from .enums.rollback_on_disable import RollbackOnDisableOrStr


class AutoTuneOptions(SdkBaseModel):
    desired_state: Optional[DesiredStateAutoTuneOptionsOrStr] = Field(default=UNSET, alias="DesiredState")
    """Whether Auto-Tune is enabled or disabled."""

    rollback_on_disable: Optional[RollbackOnDisableOrStr] = Field(default=UNSET, alias="RollbackOnDisable")
    """When disabling Auto-Tune, specify NO_ROLLBACK to retain all prior Auto-Tune settings or DEFAULT_ROLLBACK to
    revert to the OpenSearch Service defaults. If you specify DEFAULT_ROLLBACK, you must include a MaintenanceSchedule
    in the request. Otherwise, OpenSearch Service is unable to perform the rollback."""

    maintenance_schedules: Optional[list[AutoTuneMaintenanceSchedule]] = Field(
        default=UNSET, alias="MaintenanceSchedules"
    )
    """DEPRECATED. Use off-peak window instead. A list of maintenance schedules during which Auto-Tune can deploy
    changes."""

    use_off_peak_window: Optional[bool] = Field(default=UNSET, alias="UseOffPeakWindow")
    """Whether to use the domain's off-peak window to deploy configuration changes on the domain rather than a
    maintenance schedule."""


class AutoTuneOptionsDict(TypedDict):
    desired_state: NotRequired[DesiredStateAutoTuneOptionsOrStr]
    rollback_on_disable: NotRequired[RollbackOnDisableOrStr]
    maintenance_schedules: NotRequired[list[AutoTuneMaintenanceScheduleDict]]
    use_off_peak_window: NotRequired[bool]
