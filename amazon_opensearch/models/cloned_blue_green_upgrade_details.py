from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloned_blue_green_scheduled_action import ClonedBlueGreenScheduledAction, ClonedBlueGreenScheduledActionDict
from .traffic_percents import TrafficPercents, TrafficPercentsDict


class ClonedBlueGreenUpgradeDetails(SdkBaseModel):
    traffic_split: Optional[TrafficPercents] = Field(default=UNSET, alias="TrafficSplit")
    scheduled_action: Optional[ClonedBlueGreenScheduledAction] = Field(default=UNSET, alias="ScheduledAction")
    retention_in_hours: Optional[int] = Field(default=UNSET, alias="RetentionInHours")
    """The retention period, in hours, for the cluster that you cut over from."""


class ClonedBlueGreenUpgradeDetailsDict(TypedDict):
    traffic_split: NotRequired[TrafficPercentsDict]
    scheduled_action: NotRequired[ClonedBlueGreenScheduledActionDict]
    retention_in_hours: NotRequired[int]
