from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.peer_role import PeerRoleOrStr
from .enums.status_replication_peer import StatusReplicationPeerOrStr


class ReplicationPeer(SdkBaseModel):
    peer_domain_arn: Optional[str] = Field(default=UNSET, alias="PeerDomainArn")
    """The Amazon Resource Name (ARN) of the peer domain."""

    peer_role: Optional[PeerRoleOrStr] = Field(default=UNSET, alias="PeerRole")
    """The peer's role in the relationship, either PRIMARY or SECONDARY."""

    status: Optional[StatusReplicationPeerOrStr] = Field(default=UNSET, alias="Status")
    """The state of the relationship: PENDING_SETUP - replication is being established. ACTIVE - replication is running.
    SWITCHING_OVER - a planned promotion is in progress. FAILING_OVER - an unplanned promotion is in progress.
    PENDING_REMOVAL - replication is being stopped. DETACHED - the relationship has ended. EJECTED - a failover promoted
    the other domain. The former primary keeps the data it had when it was ejected and stays read-only until you remove
    the peer, or discard that data and pair again. FAILED - setup or teardown could not complete. You can still remove
    the relationship. A relationshi"""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """An explanation of why the relationship is in its current state, when more detail is available."""


class ReplicationPeerDict(TypedDict):
    peer_domain_arn: NotRequired[str]
    peer_role: NotRequired[PeerRoleOrStr]
    status: NotRequired[StatusReplicationPeerOrStr]
    status_message: NotRequired[str]
