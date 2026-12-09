from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReplicationPeer(str, Enum):
    """The state of the relationship: PENDING_SETUP - replication is being established. ACTIVE - replication is running.
    SWITCHING_OVER - a planned promotion is in progress. FAILING_OVER - an unplanned promotion is in progress.
    PENDING_REMOVAL - replication is being stopped. DETACHED - the relationship has ended. EJECTED - a failover promoted
    the other domain. The former primary keeps the data it had when it was ejected and stays read-only until you remove
    the peer, or discard that data and pair again. FAILED - setup or teardown could not complete. You can still remove
    the relationship. A relationshi"""

    PENDING_SETUP = "PENDING_SETUP"
    ACTIVE = "ACTIVE"
    SWITCHING_OVER = "SWITCHING_OVER"
    FAILING_OVER = "FAILING_OVER"
    PENDING_REMOVAL = "PENDING_REMOVAL"
    DETACHED = "DETACHED"
    EJECTED = "EJECTED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusReplicationPeerOrStr: TypeAlias = Annotated[
    StatusReplicationPeer | str, open_enum_validator(StatusReplicationPeer)
]
