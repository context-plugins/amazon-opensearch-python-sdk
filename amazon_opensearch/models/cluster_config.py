from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cold_storage_options import ColdStorageOptions, ColdStorageOptionsDict
from .enums.dedicated_master_type import DedicatedMasterTypeOrStr
from .enums.instance_type import InstanceTypeOrStr
from .enums.warm_type import WarmTypeOrStr
from .node_option import NodeOption, NodeOptionDict
from .zone_awareness_config import ZoneAwarenessConfig, ZoneAwarenessConfigDict


class ClusterConfig(SdkBaseModel):
    instance_type: Optional[InstanceTypeOrStr] = Field(default=UNSET, alias="InstanceType")
    """Instance type of data nodes in the cluster."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """Number of data nodes in the cluster. This number must be greater than 1, otherwise you receive a validation
    exception."""

    dedicated_master_enabled: Optional[bool] = Field(default=UNSET, alias="DedicatedMasterEnabled")
    """Indicates whether dedicated master nodes are enabled for the cluster.True if the cluster will use a dedicated
    master node.False if the cluster will not."""

    zone_awareness_enabled: Optional[bool] = Field(default=UNSET, alias="ZoneAwarenessEnabled")
    """Indicates whether multiple Availability Zones are enabled. For more information, see Configuring a multi-AZ
    domain in Amazon OpenSearch Service."""

    zone_awareness_config: Optional[ZoneAwarenessConfig] = Field(default=UNSET, alias="ZoneAwarenessConfig")
    dedicated_master_type: Optional[DedicatedMasterTypeOrStr] = Field(default=UNSET, alias="DedicatedMasterType")
    """OpenSearch Service instance type of the dedicated master nodes in the cluster."""

    dedicated_master_count: Optional[int] = Field(default=UNSET, alias="DedicatedMasterCount")
    """Number of dedicated master nodes in the cluster. This number must be greater than 2 and not 4, otherwise you
    receive a validation exception."""

    warm_enabled: Optional[bool] = Field(default=UNSET, alias="WarmEnabled")
    """Whether to enable warm storage for the cluster."""

    warm_type: Optional[WarmTypeOrStr] = Field(default=UNSET, alias="WarmType")
    """The instance type for the cluster's warm nodes."""

    warm_count: Optional[int] = Field(default=UNSET, alias="WarmCount")
    """The number of warm nodes in the cluster."""

    cold_storage_options: Optional[ColdStorageOptions] = Field(default=UNSET, alias="ColdStorageOptions")
    multi_az_with_standby_enabled: Optional[bool] = Field(default=UNSET, alias="MultiAZWithStandbyEnabled")
    """A boolean that indicates whether a multi-AZ domain is turned on with a standby AZ. For more information, see
    Configuring a multi-AZ domain in Amazon OpenSearch Service."""

    node_options: Optional[list[NodeOption]] = Field(default=UNSET, alias="NodeOptions")
    """List of node options for the domain."""


class ClusterConfigDict(TypedDict):
    instance_type: NotRequired[InstanceTypeOrStr]
    instance_count: NotRequired[int]
    dedicated_master_enabled: NotRequired[bool]
    zone_awareness_enabled: NotRequired[bool]
    zone_awareness_config: NotRequired[ZoneAwarenessConfigDict]
    dedicated_master_type: NotRequired[DedicatedMasterTypeOrStr]
    dedicated_master_count: NotRequired[int]
    warm_enabled: NotRequired[bool]
    warm_type: NotRequired[WarmTypeOrStr]
    warm_count: NotRequired[int]
    cold_storage_options: NotRequired[ColdStorageOptionsDict]
    multi_az_with_standby_enabled: NotRequired[bool]
    node_options: NotRequired[list[NodeOptionDict]]
