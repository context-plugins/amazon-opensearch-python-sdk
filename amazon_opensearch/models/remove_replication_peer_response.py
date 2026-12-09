from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_remove_replication_peer_response import StatusRemoveReplicationPeerResponseOrStr


class RemoveReplicationPeerResponse(SdkBaseModel):
    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainArn")
    """The Amazon Resource Name (ARN) of the domain that is no longer replicating."""

    status: Optional[StatusRemoveReplicationPeerResponseOrStr] = Field(default=UNSET, alias="Status")
    """The state of the replication relationship. This is PENDING_REMOVAL while replication is being stopped."""


class RemoveReplicationPeerResponseDict(TypedDict):
    domain_arn: NotRequired[str]
    status: NotRequired[StatusRemoveReplicationPeerResponseOrStr]
