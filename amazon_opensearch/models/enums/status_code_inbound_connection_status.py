from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeInboundConnectionStatus(str, Enum):
    """The status code for the connection. Can be one of the following: PENDING_ACCEPTANCE - Inbound connection is not
    yet accepted by the remote domain owner. APPROVED: Inbound connection is pending acceptance by the remote domain
    owner. PROVISIONING: Inbound connection is being provisioned. ACTIVE: Inbound connection is active and ready to use.
    REJECTING: Inbound connection rejection is in process. REJECTED: Inbound connection is rejected. DELETING: Inbound
    connection deletion is in progress. DELETED: Inbound connection is deleted and can no longer be used."""

    PENDING_ACCEPTANCE = "PENDING_ACCEPTANCE"
    APPROVED = "APPROVED"
    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    REJECTING = "REJECTING"
    REJECTED = "REJECTED"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusCodeInboundConnectionStatusOrStr: TypeAlias = Annotated[
    StatusCodeInboundConnectionStatus | str, open_enum_validator(StatusCodeInboundConnectionStatus)
]
