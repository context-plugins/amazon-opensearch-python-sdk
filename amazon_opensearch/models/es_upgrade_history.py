from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.upgrade_status import UpgradeStatusOrStr
from .es_upgrade_step_item import EsUpgradeStepItem, EsUpgradeStepItemDict


class EsUpgradeHistory(SdkBaseModel):
    upgrade_name: Optional[str] = Field(default=UNSET, alias="UpgradeName")
    """A string that describes the update briefly"""

    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTimestamp")
    """UTC Timestamp at which the Upgrade API call was made in "yyyy-MM-ddTHH:mm:ssZ" format."""

    upgrade_status: Optional[UpgradeStatusOrStr] = Field(default=UNSET, alias="UpgradeStatus")
    """The overall status of the update. The status can take one of the following values: In Progress Succeeded
    Succeeded with Issues Failed"""

    steps_list: Optional[list[EsUpgradeStepItem]] = Field(default=UNSET, alias="StepsList")
    """A list of UpgradeStepItem s representing information about each step performed as pard of a specific Upgrade or
    Upgrade Eligibility Check."""


class EsUpgradeHistoryDict(TypedDict):
    upgrade_name: NotRequired[str]
    start_timestamp: NotRequired[RFC3339DateTime]
    upgrade_status: NotRequired[UpgradeStatusOrStr]
    steps_list: NotRequired[list[EsUpgradeStepItemDict]]
