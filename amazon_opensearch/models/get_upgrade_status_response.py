from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.step_status_get_upgrade_status_response import StepStatusGetUpgradeStatusResponseOrStr
from .enums.upgrade_step_get_upgrade_status_response import UpgradeStepGetUpgradeStatusResponseOrStr


class GetUpgradeStatusResponse(SdkBaseModel):
    upgrade_step: Optional[UpgradeStepGetUpgradeStatusResponseOrStr] = Field(default=UNSET, alias="UpgradeStep")
    """One of three steps that an upgrade or upgrade eligibility check goes through."""

    step_status: Optional[StepStatusGetUpgradeStatusResponseOrStr] = Field(default=UNSET, alias="StepStatus")
    """The status of the current step that an upgrade is on."""

    upgrade_name: Optional[str] = Field(default=UNSET, alias="UpgradeName")
    """A string that describes the update."""


class GetUpgradeStatusResponseDict(TypedDict):
    upgrade_step: NotRequired[UpgradeStepGetUpgradeStatusResponseOrStr]
    step_status: NotRequired[StepStatusGetUpgradeStatusResponseOrStr]
    upgrade_name: NotRequired[str]
