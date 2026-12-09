from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_information import DomainInformation, DomainInformationDict
from .outbound_cross_cluster_search_connection_status import (
    OutboundCrossClusterSearchConnectionStatus,
    OutboundCrossClusterSearchConnectionStatusDict,
)


class CreateOutboundCrossClusterSearchConnectionResponse(SdkBaseModel):
    source_domain_info: Optional[DomainInformation] = Field(default=UNSET, alias="SourceDomainInfo")
    destination_domain_info: Optional[DomainInformation] = Field(default=UNSET, alias="DestinationDomainInfo")
    connection_alias: Optional[str] = Field(default=UNSET, alias="ConnectionAlias")
    """Specifies the connection alias provided during the create connection request."""

    connection_status: Optional[OutboundCrossClusterSearchConnectionStatus] = Field(
        default=UNSET, alias="ConnectionStatus"
    )
    cross_cluster_search_connection_id: Optional[str] = Field(default=UNSET, alias="CrossClusterSearchConnectionId")
    """Unique id for the created outbound connection, which is used for subsequent operations on connection."""


class CreateOutboundCrossClusterSearchConnectionResponseDict(TypedDict):
    source_domain_info: NotRequired[DomainInformationDict]
    destination_domain_info: NotRequired[DomainInformationDict]
    connection_alias: NotRequired[str]
    connection_status: NotRequired[OutboundCrossClusterSearchConnectionStatusDict]
    cross_cluster_search_connection_id: NotRequired[str]
