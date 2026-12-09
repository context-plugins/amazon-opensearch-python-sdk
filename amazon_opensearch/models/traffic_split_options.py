from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_traffic_split_options import StatusTrafficSplitOptionsOrStr
from .traffic_percents import TrafficPercents, TrafficPercentsDict


class TrafficSplitOptions(SdkBaseModel):
    current: TrafficPercents = Field(alias="Current")
    target: TrafficPercents = Field(alias="Target")
    status: StatusTrafficSplitOptionsOrStr = Field(alias="Status")
    """The status of the traffic shift."""


class TrafficSplitOptionsDict(TypedDict):
    current: TrafficPercentsDict
    target: TrafficPercentsDict
    status: StatusTrafficSplitOptionsOrStr
