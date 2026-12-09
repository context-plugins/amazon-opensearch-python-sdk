from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code_amazon_open_search_service_open_search_api import (
    StatusCodeAmazonOpenSearchServiceOpenSearchApiOrStr,
)


class OutboundConnectionStatus(SdkBaseModel):
    status_code: Optional[StatusCodeAmazonOpenSearchServiceOpenSearchApiOrStr] = Field(
        default=UNSET, alias="StatusCode"
    )
    """The status code for the outbound connection. Can be one of the following: VALIDATING - The outbound connection
    request is being validated. VALIDATION_FAILED - Validation failed for the connection request. PENDING_ACCEPTANCE:
    Outbound connection request is validated and is not yet accepted by the remote domain owner. APPROVED - Outbound
    connection has been approved by the remote domain owner for getting provisioned. PROVISIONING - Outbound connection
    request is in process. ACTIVE - Outbound connection is active and ready to use. REJECTING - Outbound connection
    rejection by remote domain owner i"""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Verbose information for the outbound connection."""


class OutboundConnectionStatusDict(TypedDict):
    status_code: NotRequired[StatusCodeAmazonOpenSearchServiceOpenSearchApiOrStr]
    message: NotRequired[str]
