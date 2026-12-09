from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeOutboundCrossClusterSearchConnectionStatus(str, Enum):
    """The state code for outbound connection. This can be one of the following: VALIDATING: The outbound connection
    request is being validated. VALIDATION_FAILED: Validation failed for the connection request. PENDING_ACCEPTANCE:
    Outbound connection request is validated and is not yet accepted by destination domain owner. PROVISIONING: Outbound
    connection request is in process. ACTIVE: Outbound connection is active and ready to use. REJECTED: Outbound
    connection request is rejected by destination domain owner. DELETING: Outbound connection deletion is in progress.
    DELETED: Outbound connection is dele"""

    PENDING_ACCEPTANCE = "PENDING_ACCEPTANCE"
    VALIDATING = "VALIDATING"
    VALIDATION_FAILED = "VALIDATION_FAILED"
    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    REJECTED = "REJECTED"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusCodeOutboundCrossClusterSearchConnectionStatusOrStr: TypeAlias = Annotated[
    StatusCodeOutboundCrossClusterSearchConnectionStatus | str,
    open_enum_validator(StatusCodeOutboundCrossClusterSearchConnectionStatus),
]
