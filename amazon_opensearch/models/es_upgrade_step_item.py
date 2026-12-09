from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.upgrade_step import UpgradeStepOrStr
from .enums.upgrade_step_status import UpgradeStepStatusOrStr


class EsUpgradeStepItem(SdkBaseModel):
    upgrade_step: Optional[UpgradeStepOrStr] = Field(default=UNSET, alias="UpgradeStep")
    """Represents one of 3 steps that an Upgrade or Upgrade Eligibility Check does through: PreUpgradeCheck Snapshot
    Upgrade"""

    upgrade_step_status: Optional[UpgradeStepStatusOrStr] = Field(default=UNSET, alias="UpgradeStepStatus")
    """The status of a particular step during an upgrade. The status can take one of the following values: In Progress
    Succeeded Succeeded with Issues Failed"""

    issues: Optional[list[str]] = Field(default=UNSET, alias="Issues")
    """A list of strings containing detailed information about the errors encountered in a particular step."""

    progress_percent: Optional[float] = Field(default=UNSET, alias="ProgressPercent")
    """The Floating point value representing progress percentage of a particular step."""


class EsUpgradeStepItemDict(TypedDict):
    upgrade_step: NotRequired[UpgradeStepOrStr]
    upgrade_step_status: NotRequired[UpgradeStepStatusOrStr]
    issues: NotRequired[list[str]]
    progress_percent: NotRequired[float]
