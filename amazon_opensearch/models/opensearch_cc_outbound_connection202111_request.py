from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_properties import ConnectionProperties, ConnectionPropertiesDict
from .domain_information_container import DomainInformationContainer, DomainInformationContainerDict
from .enums.connection_mode import ConnectionModeOrStr


class OpensearchCcOutboundConnection202111Request(SdkBaseModel):
    local_domain_info: DomainInformationContainer = Field(alias="LocalDomainInfo")
    remote_domain_info: DomainInformationContainer = Field(alias="RemoteDomainInfo")
    connection_alias: str = Field(alias="ConnectionAlias")
    """Name of the connection."""

    connection_mode: Optional[ConnectionModeOrStr] = Field(default=UNSET, alias="ConnectionMode")
    """The connection mode."""

    connection_properties: Optional[ConnectionProperties] = Field(default=UNSET, alias="ConnectionProperties")


class OpensearchCcOutboundConnection202111RequestDict(TypedDict):
    local_domain_info: DomainInformationContainerDict
    remote_domain_info: DomainInformationContainerDict
    connection_alias: str
    connection_mode: NotRequired[ConnectionModeOrStr]
    connection_properties: NotRequired[ConnectionPropertiesDict]
