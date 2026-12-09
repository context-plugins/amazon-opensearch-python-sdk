from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dedicated_master_type_elasticsearch_cluster_config import DedicatedMasterTypeElasticsearchClusterConfigOrStr
from .enums.instance_type_elasticsearch_cluster_config import InstanceTypeElasticsearchClusterConfigOrStr
from .enums.warm_type_elasticsearch_cluster_config import WarmTypeElasticsearchClusterConfigOrStr
from .es_cold_storage_options import EsColdStorageOptions, EsColdStorageOptionsDict
from .es_zone_awareness_config import EsZoneAwarenessConfig, EsZoneAwarenessConfigDict


class ElasticsearchClusterConfig(SdkBaseModel):
    instance_type: Optional[InstanceTypeElasticsearchClusterConfigOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type for an Elasticsearch cluster. UltraWarm instance types are not supported for data instances."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances in the specified domain cluster."""

    dedicated_master_enabled: Optional[bool] = Field(default=UNSET, alias="DedicatedMasterEnabled")
    """A boolean value to indicate whether a dedicated master node is enabled. See About Dedicated Master Nodes for more
    information."""

    zone_awareness_enabled: Optional[bool] = Field(default=UNSET, alias="ZoneAwarenessEnabled")
    """A boolean value to indicate whether zone awareness is enabled. See About Zone Awareness for more information."""

    zone_awareness_config: Optional[EsZoneAwarenessConfig] = Field(default=UNSET, alias="ZoneAwarenessConfig")
    dedicated_master_type: Optional[DedicatedMasterTypeElasticsearchClusterConfigOrStr] = Field(
        default=UNSET, alias="DedicatedMasterType"
    )
    """The instance type for a dedicated master node."""

    dedicated_master_count: Optional[int] = Field(default=UNSET, alias="DedicatedMasterCount")
    """Total number of dedicated master nodes, active and on standby, for the cluster."""

    warm_enabled: Optional[bool] = Field(default=UNSET, alias="WarmEnabled")
    """True to enable warm storage."""

    warm_type: Optional[WarmTypeElasticsearchClusterConfigOrStr] = Field(default=UNSET, alias="WarmType")
    """The instance type for the Elasticsearch cluster's warm nodes."""

    warm_count: Optional[int] = Field(default=UNSET, alias="WarmCount")
    """The number of warm nodes in the cluster."""

    cold_storage_options: Optional[EsColdStorageOptions] = Field(default=UNSET, alias="ColdStorageOptions")


class ElasticsearchClusterConfigDict(TypedDict):
    instance_type: NotRequired[InstanceTypeElasticsearchClusterConfigOrStr]
    instance_count: NotRequired[int]
    dedicated_master_enabled: NotRequired[bool]
    zone_awareness_enabled: NotRequired[bool]
    zone_awareness_config: NotRequired[EsZoneAwarenessConfigDict]
    dedicated_master_type: NotRequired[DedicatedMasterTypeElasticsearchClusterConfigOrStr]
    dedicated_master_count: NotRequired[int]
    warm_enabled: NotRequired[bool]
    warm_type: NotRequired[WarmTypeElasticsearchClusterConfigOrStr]
    warm_count: NotRequired[int]
    cold_storage_options: NotRequired[EsColdStorageOptionsDict]
