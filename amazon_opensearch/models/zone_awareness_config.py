from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ZoneAwarenessConfig(SdkBaseModel):
    availability_zone_count: Optional[int] = Field(default=UNSET, alias="AvailabilityZoneCount")
    """If you enabled multiple Availability Zones, this value is the number of zones that you want the domain to use.
    Valid values are 2 and 3. If your domain is provisioned within a VPC, this value be equal to number of subnets."""


class ZoneAwarenessConfigDict(TypedDict):
    availability_zone_count: NotRequired[int]
