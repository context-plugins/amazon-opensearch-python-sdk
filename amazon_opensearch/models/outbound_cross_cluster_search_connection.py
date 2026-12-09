from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_information import DomainInformation, DomainInformationDict
from .outbound_cross_cluster_search_connection_status import (
    OutboundCrossClusterSearchConnectionStatus,
    OutboundCrossClusterSearchConnectionStatusDict,
)


class OutboundCrossClusterSearchConnection(SdkBaseModel):
    source_domain_info: Optional[DomainInformation] = Field(default=UNSET, alias="SourceDomainInfo")
    destination_domain_info: Optional[DomainInformation] = Field(default=UNSET, alias="DestinationDomainInfo")
    cross_cluster_search_connection_id: Optional[str] = Field(default=UNSET, alias="CrossClusterSearchConnectionId")
    """Specifies the connection id for the outbound cross-cluster search connection."""

    connection_alias: Optional[str] = Field(default=UNSET, alias="ConnectionAlias")
    """Specifies the connection alias for the outbound cross-cluster search connection."""

    connection_status: Optional[OutboundCrossClusterSearchConnectionStatus] = Field(
        default=UNSET, alias="ConnectionStatus"
    )


class OutboundCrossClusterSearchConnectionDict(TypedDict):
    source_domain_info: NotRequired[DomainInformationDict]
    destination_domain_info: NotRequired[DomainInformationDict]
    cross_cluster_search_connection_id: NotRequired[str]
    connection_alias: NotRequired[str]
    connection_status: NotRequired[OutboundCrossClusterSearchConnectionStatusDict]
