from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.step_status import StepStatusOrStr
from .enums.upgrade_step import UpgradeStepOrStr


class EsGetUpgradeStatusResponse(SdkBaseModel):
    upgrade_step: Optional[UpgradeStepOrStr] = Field(default=UNSET, alias="UpgradeStep")
    """Represents one of 3 steps that an Upgrade or Upgrade Eligibility Check does through: PreUpgradeCheck Snapshot
    Upgrade"""

    step_status: Optional[StepStatusOrStr] = Field(default=UNSET, alias="StepStatus")
    """One of 4 statuses that a step can go through returned as part of the GetUpgradeStatusResponse object. The status
    can take one of the following values: In Progress Succeeded Succeeded with Issues Failed"""

    upgrade_name: Optional[str] = Field(default=UNSET, alias="UpgradeName")
    """A string that describes the update briefly"""


class EsGetUpgradeStatusResponseDict(TypedDict):
    upgrade_step: NotRequired[UpgradeStepOrStr]
    step_status: NotRequired[StepStatusOrStr]
    upgrade_name: NotRequired[str]
