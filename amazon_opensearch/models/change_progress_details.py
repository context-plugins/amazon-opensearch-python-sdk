from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.config_change_status import ConfigChangeStatusOrStr
from .enums.initiated_by import InitiatedByOrStr


class ChangeProgressDetails(SdkBaseModel):
    change_id: Optional[str] = Field(default=UNSET, alias="ChangeId")
    """The ID of the configuration change."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message corresponding to the status of the configuration change."""

    config_change_status: Optional[ConfigChangeStatusOrStr] = Field(default=UNSET, alias="ConfigChangeStatus")
    """The current status of the configuration change."""

    initiated_by: Optional[InitiatedByOrStr] = Field(default=UNSET, alias="InitiatedBy")
    """The IAM principal who initiated the configuration change."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time that the configuration change was initiated, in Universal Coordinated Time (UTC)."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The last time that the configuration change was updated."""


class ChangeProgressDetailsDict(TypedDict):
    change_id: NotRequired[str]
    message: NotRequired[str]
    config_change_status: NotRequired[ConfigChangeStatusOrStr]
    initiated_by: NotRequired[InitiatedByOrStr]
    start_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
