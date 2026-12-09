from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TrafficPercents(SdkBaseModel):
    primary_read_traffic_percent: int = Field(alias="PrimaryReadTrafficPercent")
    """The percentage of search traffic sent to the primary cluster."""

    clone_read_traffic_percent: int = Field(alias="CloneReadTrafficPercent")
    """The percentage of search traffic sent to the cloned cluster."""


class TrafficPercentsDict(TypedDict):
    primary_read_traffic_percent: int
    clone_read_traffic_percent: int
