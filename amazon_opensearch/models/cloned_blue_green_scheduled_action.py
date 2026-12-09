from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action import ActionOrStr


class ClonedBlueGreenScheduledAction(SdkBaseModel):
    action: Optional[ActionOrStr] = Field(default=UNSET, alias="Action")
    """The action that the service takes."""

    scheduled_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScheduledTime")
    """The time at which the service takes the action."""


class ClonedBlueGreenScheduledActionDict(TypedDict):
    action: NotRequired[ActionOrStr]
    scheduled_time: NotRequired[RFC3339DateTime]
