from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeInboundCrossClusterSearchConnectionStatus(str, Enum):
    """The state code for inbound connection. This can be one of the following: PENDING_ACCEPTANCE: Inbound connection
    is not yet accepted by destination domain owner. APPROVED: Inbound connection is pending acceptance by destination
    domain owner. REJECTING: Inbound connection rejection is in process. REJECTED: Inbound connection is rejected.
    DELETING: Inbound connection deletion is in progress. DELETED: Inbound connection is deleted and cannot be used
    further."""

    PENDING_ACCEPTANCE = "PENDING_ACCEPTANCE"
    APPROVED = "APPROVED"
    REJECTING = "REJECTING"
    REJECTED = "REJECTED"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusCodeInboundCrossClusterSearchConnectionStatusOrStr: TypeAlias = Annotated[
    StatusCodeInboundCrossClusterSearchConnectionStatus | str,
    open_enum_validator(StatusCodeInboundCrossClusterSearchConnectionStatus),
]
