from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_information import DomainInformation, DomainInformationDict
from .inbound_cross_cluster_search_connection_status import (
    InboundCrossClusterSearchConnectionStatus,
    InboundCrossClusterSearchConnectionStatusDict,
)


class InboundCrossClusterSearchConnection(SdkBaseModel):
    source_domain_info: Optional[DomainInformation] = Field(default=UNSET, alias="SourceDomainInfo")
    destination_domain_info: Optional[DomainInformation] = Field(default=UNSET, alias="DestinationDomainInfo")
    cross_cluster_search_connection_id: Optional[str] = Field(default=UNSET, alias="CrossClusterSearchConnectionId")
    """Specifies the connection id for the inbound cross-cluster search connection."""

    connection_status: Optional[InboundCrossClusterSearchConnectionStatus] = Field(
        default=UNSET, alias="ConnectionStatus"
    )


class InboundCrossClusterSearchConnectionDict(TypedDict):
    source_domain_info: NotRequired[DomainInformationDict]
    destination_domain_info: NotRequired[DomainInformationDict]
    cross_cluster_search_connection_id: NotRequired[str]
    connection_status: NotRequired[InboundCrossClusterSearchConnectionStatusDict]
