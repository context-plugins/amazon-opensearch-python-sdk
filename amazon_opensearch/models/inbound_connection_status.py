from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code_inbound_connection_status import StatusCodeInboundConnectionStatusOrStr


class InboundConnectionStatus(SdkBaseModel):
    status_code: Optional[StatusCodeInboundConnectionStatusOrStr] = Field(default=UNSET, alias="StatusCode")
    """The status code for the connection. Can be one of the following: PENDING_ACCEPTANCE - Inbound connection is not
    yet accepted by the remote domain owner. APPROVED: Inbound connection is pending acceptance by the remote domain
    owner. PROVISIONING: Inbound connection is being provisioned. ACTIVE: Inbound connection is active and ready to use.
    REJECTING: Inbound connection rejection is in process. REJECTED: Inbound connection is rejected. DELETING: Inbound
    connection deletion is in progress. DELETED: Inbound connection is deleted and can no longer be used."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Information about the connection."""


class InboundConnectionStatusDict(TypedDict):
    status_code: NotRequired[StatusCodeInboundConnectionStatusOrStr]
    message: NotRequired[str]
