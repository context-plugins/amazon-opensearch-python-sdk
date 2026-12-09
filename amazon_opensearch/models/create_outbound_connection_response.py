from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_properties import ConnectionProperties, ConnectionPropertiesDict
from .domain_information_container import DomainInformationContainer, DomainInformationContainerDict
from .enums.connection_mode import ConnectionModeOrStr
from .outbound_connection_status import OutboundConnectionStatus, OutboundConnectionStatusDict


class CreateOutboundConnectionResponse(SdkBaseModel):
    local_domain_info: Optional[DomainInformationContainer] = Field(default=UNSET, alias="LocalDomainInfo")
    remote_domain_info: Optional[DomainInformationContainer] = Field(default=UNSET, alias="RemoteDomainInfo")
    connection_alias: Optional[str] = Field(default=UNSET, alias="ConnectionAlias")
    """Name of the connection."""

    connection_status: Optional[OutboundConnectionStatus] = Field(default=UNSET, alias="ConnectionStatus")
    connection_id: Optional[str] = Field(default=UNSET, alias="ConnectionId")
    """The unique identifier for the created outbound connection, which is used for subsequent operations on the
    connection."""

    connection_mode: Optional[ConnectionModeOrStr] = Field(default=UNSET, alias="ConnectionMode")
    """The connection mode."""

    connection_properties: Optional[ConnectionProperties] = Field(default=UNSET, alias="ConnectionProperties")


class CreateOutboundConnectionResponseDict(TypedDict):
    local_domain_info: NotRequired[DomainInformationContainerDict]
    remote_domain_info: NotRequired[DomainInformationContainerDict]
    connection_alias: NotRequired[str]
    connection_status: NotRequired[OutboundConnectionStatusDict]
    connection_id: NotRequired[str]
    connection_mode: NotRequired[ConnectionModeOrStr]
    connection_properties: NotRequired[ConnectionPropertiesDict]
