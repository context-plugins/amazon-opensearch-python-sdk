from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.upgrade_step_status_upgrade_step_item import UpgradeStepStatusUpgradeStepItemOrStr
from .enums.upgrade_step_upgrade_step_item import UpgradeStepUpgradeStepItemOrStr


class UpgradeStepItem(SdkBaseModel):
    upgrade_step: Optional[UpgradeStepUpgradeStepItemOrStr] = Field(default=UNSET, alias="UpgradeStep")
    """One of three steps that an upgrade or upgrade eligibility check goes through: PreUpgradeCheck Snapshot Upgrade"""

    upgrade_step_status: Optional[UpgradeStepStatusUpgradeStepItemOrStr] = Field(
        default=UNSET, alias="UpgradeStepStatus"
    )
    """The current status of the upgrade. The status can take one of the following values: In Progress Succeeded
    Succeeded with Issues Failed"""

    issues: Optional[list[str]] = Field(default=UNSET, alias="Issues")
    """A list of strings containing detailed information about the errors encountered in a particular step."""

    progress_percent: Optional[float] = Field(default=UNSET, alias="ProgressPercent")
    """The floating point value representing the progress percentage of a particular step."""


class UpgradeStepItemDict(TypedDict):
    upgrade_step: NotRequired[UpgradeStepUpgradeStepItemOrStr]
    upgrade_step_status: NotRequired[UpgradeStepStatusUpgradeStepItemOrStr]
    issues: NotRequired[list[str]]
    progress_percent: NotRequired[float]
