from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code_inbound_cross_cluster_search_connection_status import (
    StatusCodeInboundCrossClusterSearchConnectionStatusOrStr,
)


class InboundCrossClusterSearchConnectionStatusAmazonOpenSearchServiceOperationsApi(SdkBaseModel):
    status_code: Optional[StatusCodeInboundCrossClusterSearchConnectionStatusOrStr] = Field(
        default=UNSET, alias="StatusCode"
    )
    """The state code for inbound connection. This can be one of the following: PENDING_ACCEPTANCE: Inbound connection
    is not yet accepted by destination domain owner. APPROVED: Inbound connection is pending acceptance by destination
    domain owner. REJECTING: Inbound connection rejection is in process. REJECTED: Inbound connection is rejected.
    DELETING: Inbound connection deletion is in progress. DELETED: Inbound connection is deleted and cannot be used
    further."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Specifies verbose information for the inbound connection status."""


class InboundCrossClusterSearchConnectionStatusAmazonOpenSearchServiceOperationsApiDict(TypedDict):
    status_code: NotRequired[StatusCodeInboundCrossClusterSearchConnectionStatusOrStr]
    message: NotRequired[str]
