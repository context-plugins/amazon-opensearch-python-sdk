from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.upgrade_status_upgrade_history import UpgradeStatusUpgradeHistoryOrStr
from .upgrade_step_item import UpgradeStepItem, UpgradeStepItemDict


class UpgradeHistory(SdkBaseModel):
    upgrade_name: Optional[str] = Field(default=UNSET, alias="UpgradeName")
    """A string that describes the upgrade."""

    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTimestamp")
    """UTC timestamp at which the upgrade API call was made, in the format yyyy-MM-ddTHH:mm:ssZ."""

    upgrade_status: Optional[UpgradeStatusUpgradeHistoryOrStr] = Field(default=UNSET, alias="UpgradeStatus")
    """The current status of the upgrade. The status can take one of the following values: In Progress Succeeded
    Succeeded with Issues Failed"""

    steps_list: Optional[list[UpgradeStepItem]] = Field(default=UNSET, alias="StepsList")
    """A list of each step performed as part of a specific upgrade or upgrade eligibility check."""


class UpgradeHistoryDict(TypedDict):
    upgrade_name: NotRequired[str]
    start_timestamp: NotRequired[RFC3339DateTime]
    upgrade_status: NotRequired[UpgradeStatusUpgradeHistoryOrStr]
    steps_list: NotRequired[list[UpgradeStepItemDict]]
