from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_action import ScheduledAction, ScheduledActionDict


class UpdateScheduledActionResponse(SdkBaseModel):
    scheduled_action: Optional[ScheduledAction] = Field(default=UNSET, alias="ScheduledAction")


class UpdateScheduledActionResponseDict(TypedDict):
    scheduled_action: NotRequired[ScheduledActionDict]
