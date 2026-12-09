from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsZoneAwarenessConfig(SdkBaseModel):
    availability_zone_count: Optional[int] = Field(default=UNSET, alias="AvailabilityZoneCount")
    """An integer value to indicate the number of availability zones for a domain when zone awareness is enabled. This
    should be equal to number of subnets if VPC endpoints is enabled"""


class EsZoneAwarenessConfigDict(TypedDict):
    availability_zone_count: NotRequired[int]
