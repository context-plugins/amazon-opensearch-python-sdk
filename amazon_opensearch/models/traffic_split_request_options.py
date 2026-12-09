from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TrafficSplitRequestOptions(SdkBaseModel):
    strategy: Literal["ShiftReadTrafficPercent"] = Field(default="ShiftReadTrafficPercent", alias="Strategy")
    """The traffic shifting strategy. The only valid value is ShiftReadTrafficPercent."""

    clone_read_traffic_percent: int = Field(alias="CloneReadTrafficPercent")
    """The percentage of search traffic, from 0 to 100, to send to the cloned cluster. The rest goes to the primary
    cluster."""


class TrafficSplitRequestOptionsDict(TypedDict):
    strategy: Literal["ShiftReadTrafficPercent"]
    clone_read_traffic_percent: int
