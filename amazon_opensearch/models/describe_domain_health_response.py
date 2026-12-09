from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.cluster_health import ClusterHealthOrStr
from .enums.domain_state import DomainStateOrStr
from .enums.master_node import MasterNodeOrStr
from .environment_info import EnvironmentInfo, EnvironmentInfoDict


class DescribeDomainHealthResponse(SdkBaseModel):
    domain_state: Optional[DomainStateOrStr] = Field(default=UNSET, alias="DomainState")
    """The current state of the domain. Processing - The domain has updates in progress. Active - Requested changes have
    been processed and deployed to the domain."""

    availability_zone_count: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneCount")
    """The number of Availability Zones configured for the domain. If the service is unable to fetch this information,
    it will return NotAvailable."""

    active_availability_zone_count: Optional[str] = Field(default=UNSET, alias="ActiveAvailabilityZoneCount")
    """The number of active Availability Zones configured for the domain. If the service is unable to fetch this
    information, it will return NotAvailable."""

    stand_by_availability_zone_count: Optional[str] = Field(default=UNSET, alias="StandByAvailabilityZoneCount")
    """The number of standby Availability Zones configured for the domain. If the service is unable to fetch this
    information, it will return NotAvailable."""

    data_node_count: Optional[str] = Field(default=UNSET, alias="DataNodeCount")
    """The number of data nodes configured for the domain. If the service is unable to fetch this information, it will
    return NotAvailable."""

    dedicated_master: Optional[bool] = Field(default=UNSET, alias="DedicatedMaster")
    """A boolean that indicates if dedicated master nodes are activated for the domain."""

    master_eligible_node_count: Optional[str] = Field(default=UNSET, alias="MasterEligibleNodeCount")
    """The number of nodes that can be elected as a master node. If dedicated master nodes is turned on, this value is
    the number of dedicated master nodes configured for the domain. If the service is unable to fetch this information,
    it will return NotAvailable."""

    warm_node_count: Optional[str] = Field(default=UNSET, alias="WarmNodeCount")
    """The number of warm nodes configured for the domain."""

    master_node: Optional[MasterNodeOrStr] = Field(default=UNSET, alias="MasterNode")
    """Indicates whether the domain has an elected master node. Available - The domain has an elected master node.
    UnAvailable - The master node hasn't yet been elected, and a quorum to elect a new master node hasn't been
    reached."""

    cluster_health: Optional[ClusterHealthOrStr] = Field(default=UNSET, alias="ClusterHealth")
    """The current health status of your cluster. Red - At least one primary shard is not allocated to any node. Yellow
    - All primary shards are allocated to nodes, but some replicas aren’t. Green - All primary shards and their replicas
    are allocated to nodes. NotAvailable - Unable to retrieve cluster health."""

    total_shards: Optional[str] = Field(default=UNSET, alias="TotalShards")
    """The total number of primary and replica shards for the domain."""

    total_un_assigned_shards: Optional[str] = Field(default=UNSET, alias="TotalUnAssignedShards")
    """The total number of primary and replica shards not allocated to any of the nodes for the cluster."""

    environment_information: Optional[list[EnvironmentInfo]] = Field(default=UNSET, alias="EnvironmentInformation")
    """A list of EnvironmentInfo for the domain."""


class DescribeDomainHealthResponseDict(TypedDict):
    domain_state: NotRequired[DomainStateOrStr]
    availability_zone_count: NotRequired[str]
    active_availability_zone_count: NotRequired[str]
    stand_by_availability_zone_count: NotRequired[str]
    data_node_count: NotRequired[str]
    dedicated_master: NotRequired[bool]
    master_eligible_node_count: NotRequired[str]
    warm_node_count: NotRequired[str]
    master_node: NotRequired[MasterNodeOrStr]
    cluster_health: NotRequired[ClusterHealthOrStr]
    total_shards: NotRequired[str]
    total_un_assigned_shards: NotRequired[str]
    environment_information: NotRequired[list[EnvironmentInfoDict]]
