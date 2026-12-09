from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityDetails(SdkBaseModel):
    capacity_in_ocu: Optional[float] = Field(default=UNSET, alias="capacityInOcu")
    """The current capacity in OpenSearch Compute Units (OCUs)."""

    autoscaling_status: Optional[str] = Field(default=UNSET, alias="autoscalingStatus")
    """The current autoscaling status for the collection group."""


class CapacityDetailsDict(TypedDict):
    capacity_in_ocu: NotRequired[float]
    autoscaling_status: NotRequired[str]
