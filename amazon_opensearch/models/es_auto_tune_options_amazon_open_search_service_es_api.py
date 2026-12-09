from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.desired_state_variant_upvjhq import DesiredStateVariantUpvjhqOrStr
from .enums.rollback_on_disable_es_auto_tune_options import RollbackOnDisableEsAutoTuneOptionsOrStr
from .es_auto_tune_maintenance_schedule import EsAutoTuneMaintenanceSchedule, EsAutoTuneMaintenanceScheduleDict


class EsAutoTuneOptionsAmazonOpenSearchServiceEsApi(SdkBaseModel):
    desired_state: Optional[DesiredStateVariantUpvjhqOrStr] = Field(default=UNSET, alias="DesiredState")
    """Specifies the Auto-Tune desired state. Valid values are ENABLED, DISABLED."""

    rollback_on_disable: Optional[RollbackOnDisableEsAutoTuneOptionsOrStr] = Field(
        default=UNSET, alias="RollbackOnDisable"
    )
    """Specifies the rollback state while disabling Auto-Tune for the domain. Valid values are NO_ROLLBACK,
    DEFAULT_ROLLBACK."""

    maintenance_schedules: Optional[list[EsAutoTuneMaintenanceSchedule]] = Field(
        default=UNSET, alias="MaintenanceSchedules"
    )
    """Specifies list of maitenance schedules. See the Developer Guide for more information."""


class EsAutoTuneOptionsAmazonOpenSearchServiceEsApiDict(TypedDict):
    desired_state: NotRequired[DesiredStateVariantUpvjhqOrStr]
    rollback_on_disable: NotRequired[RollbackOnDisableEsAutoTuneOptionsOrStr]
    maintenance_schedules: NotRequired[list[EsAutoTuneMaintenanceScheduleDict]]
