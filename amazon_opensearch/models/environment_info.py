from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone_info import AvailabilityZoneInfo, AvailabilityZoneInfoDict


class EnvironmentInfo(SdkBaseModel):
    availability_zone_information: Optional[list[AvailabilityZoneInfo]] = Field(
        default=UNSET, alias="AvailabilityZoneInformation"
    )
    """A list of AvailabilityZoneInfo for the domain."""


class EnvironmentInfoDict(TypedDict):
    availability_zone_information: NotRequired[list[AvailabilityZoneInfoDict]]
