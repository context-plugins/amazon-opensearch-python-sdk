from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeAmazonOpenSearchServiceOpenSearchApi(str, Enum):
    """The status code for the outbound connection. Can be one of the following: VALIDATING - The outbound connection
    request is being validated. VALIDATION_FAILED - Validation failed for the connection request. PENDING_ACCEPTANCE:
    Outbound connection request is validated and is not yet accepted by the remote domain owner. APPROVED - Outbound
    connection has been approved by the remote domain owner for getting provisioned. PROVISIONING - Outbound connection
    request is in process. ACTIVE - Outbound connection is active and ready to use. REJECTING - Outbound connection
    rejection by remote domain owner i"""

    VALIDATING = "VALIDATING"
    VALIDATION_FAILED = "VALIDATION_FAILED"
    PENDING_ACCEPTANCE = "PENDING_ACCEPTANCE"
    APPROVED = "APPROVED"
    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    REJECTING = "REJECTING"
    REJECTED = "REJECTED"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusCodeAmazonOpenSearchServiceOpenSearchApiOrStr: TypeAlias = Annotated[
    StatusCodeAmazonOpenSearchServiceOpenSearchApi | str,
    open_enum_validator(StatusCodeAmazonOpenSearchServiceOpenSearchApi),
]
