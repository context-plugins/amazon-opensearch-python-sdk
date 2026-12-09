from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_type_domain_nodes_status import InstanceTypeDomainNodesStatusOrStr
from .enums.node_status import NodeStatusOrStr
from .enums.node_type_domain_nodes_status import NodeTypeDomainNodesStatusOrStr
from .enums.storage_volume_type import StorageVolumeTypeOrStr


class DomainNodesStatus(SdkBaseModel):
    node_id: Optional[str] = Field(default=UNSET, alias="NodeId")
    """The ID of the node."""

    node_type: Optional[NodeTypeDomainNodesStatusOrStr] = Field(default=UNSET, alias="NodeType")
    """Indicates whether the nodes is a data, master, or UltraWarm node."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the node."""

    instance_type: Optional[InstanceTypeDomainNodesStatusOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type information of the node."""

    node_status: Optional[NodeStatusOrStr] = Field(default=UNSET, alias="NodeStatus")
    """Indicates if the node is active or in standby."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """Indicates if the node has EBS or instance storage."""

    storage_volume_type: Optional[StorageVolumeTypeOrStr] = Field(default=UNSET, alias="StorageVolumeType")
    """If the nodes has EBS storage, indicates if the volume type is gp2 or gp3. Only applicable for data nodes."""

    storage_size: Optional[str] = Field(default=UNSET, alias="StorageSize")
    """The storage size of the node, in GiB."""


class DomainNodesStatusDict(TypedDict):
    node_id: NotRequired[str]
    node_type: NotRequired[NodeTypeDomainNodesStatusOrStr]
    availability_zone: NotRequired[str]
    instance_type: NotRequired[InstanceTypeDomainNodesStatusOrStr]
    node_status: NotRequired[NodeStatusOrStr]
    storage_type: NotRequired[str]
    storage_volume_type: NotRequired[StorageVolumeTypeOrStr]
    storage_size: NotRequired[str]
