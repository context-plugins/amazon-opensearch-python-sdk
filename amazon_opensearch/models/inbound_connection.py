from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_information_container import DomainInformationContainer, DomainInformationContainerDict
from .enums.connection_mode import ConnectionModeOrStr
from .inbound_connection_status import InboundConnectionStatus, InboundConnectionStatusDict


class InboundConnection(SdkBaseModel):
    local_domain_info: Optional[DomainInformationContainer] = Field(default=UNSET, alias="LocalDomainInfo")
    remote_domain_info: Optional[DomainInformationContainer] = Field(default=UNSET, alias="RemoteDomainInfo")
    connection_id: Optional[str] = Field(default=UNSET, alias="ConnectionId")
    """The unique identifier of the connection."""

    connection_status: Optional[InboundConnectionStatus] = Field(default=UNSET, alias="ConnectionStatus")
    connection_mode: Optional[ConnectionModeOrStr] = Field(default=UNSET, alias="ConnectionMode")
    """The connection mode."""


class InboundConnectionDict(TypedDict):
    local_domain_info: NotRequired[DomainInformationContainerDict]
    remote_domain_info: NotRequired[DomainInformationContainerDict]
    connection_id: NotRequired[str]
    connection_status: NotRequired[InboundConnectionStatusDict]
    connection_mode: NotRequired[ConnectionModeOrStr]
