from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code_outbound_cross_cluster_search_connection_status import (
    StatusCodeOutboundCrossClusterSearchConnectionStatusOrStr,
)


class OutboundCrossClusterSearchConnectionStatus(SdkBaseModel):
    status_code: Optional[StatusCodeOutboundCrossClusterSearchConnectionStatusOrStr] = Field(
        default=UNSET, alias="StatusCode"
    )
    """The state code for outbound connection. This can be one of the following: VALIDATING: The outbound connection
    request is being validated. VALIDATION_FAILED: Validation failed for the connection request. PENDING_ACCEPTANCE:
    Outbound connection request is validated and is not yet accepted by destination domain owner. PROVISIONING: Outbound
    connection request is in process. ACTIVE: Outbound connection is active and ready to use. REJECTED: Outbound
    connection request is rejected by destination domain owner. DELETING: Outbound connection deletion is in progress.
    DELETED: Outbound connection is dele"""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Specifies verbose information for the outbound connection status."""


class OutboundCrossClusterSearchConnectionStatusDict(TypedDict):
    status_code: NotRequired[StatusCodeOutboundCrossClusterSearchConnectionStatusOrStr]
    message: NotRequired[str]
