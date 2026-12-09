from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.role import RoleOrStr
from .replication_peer import ReplicationPeer, ReplicationPeerDict


class DescribeDomainReplicationResponse(SdkBaseModel):
    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainArn")
    """The Amazon Resource Name (ARN) of the domain described."""

    role: Optional[RoleOrStr] = Field(default=UNSET, alias="Role")
    """The domain's role in the arrangement, either PRIMARY or SECONDARY. Absent when the domain is not replicating."""

    peers: Optional[list[ReplicationPeer]] = Field(default=UNSET, alias="Peers")
    """The domains that this domain replicates with. Each entry carries the state of that one relationship. Empty when
    the domain is not replicating."""


class DescribeDomainReplicationResponseDict(TypedDict):
    domain_arn: NotRequired[str]
    role: NotRequired[RoleOrStr]
    peers: NotRequired[list[ReplicationPeerDict]]
