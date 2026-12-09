from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.zone_status import ZoneStatusOrStr


class AvailabilityZoneInfo(SdkBaseModel):
    availability_zone_name: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneName")
    """The name of the Availability Zone."""

    zone_status: Optional[ZoneStatusOrStr] = Field(default=UNSET, alias="ZoneStatus")
    """The current state of the Availability Zone. Current options are Active and StandBy. Active - Data nodes in the
    Availability Zone are in use. StandBy - Data nodes in the Availability Zone are in a standby state. NotAvailable -
    Unable to retrieve information."""

    configured_data_node_count: Optional[str] = Field(default=UNSET, alias="ConfiguredDataNodeCount")
    """The total number of data nodes configured in the Availability Zone."""

    available_data_node_count: Optional[str] = Field(default=UNSET, alias="AvailableDataNodeCount")
    """The number of data nodes active in the Availability Zone."""

    total_shards: Optional[str] = Field(default=UNSET, alias="TotalShards")
    """The total number of primary and replica shards in the Availability Zone."""

    total_un_assigned_shards: Optional[str] = Field(default=UNSET, alias="TotalUnAssignedShards")
    """The total number of primary and replica shards that aren't allocated to any of the nodes in the Availability
    Zone."""


class AvailabilityZoneInfoDict(TypedDict):
    availability_zone_name: NotRequired[str]
    zone_status: NotRequired[ZoneStatusOrStr]
    configured_data_node_count: NotRequired[str]
    available_data_node_count: NotRequired[str]
    total_shards: NotRequired[str]
    total_un_assigned_shards: NotRequired[str]
