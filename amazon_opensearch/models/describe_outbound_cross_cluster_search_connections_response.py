from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .outbound_cross_cluster_search_connection import (
    OutboundCrossClusterSearchConnection,
    OutboundCrossClusterSearchConnectionDict,
)


class DescribeOutboundCrossClusterSearchConnectionsResponse(SdkBaseModel):
    cross_cluster_search_connections: Optional[list[OutboundCrossClusterSearchConnection]] = Field(
        default=UNSET, alias="CrossClusterSearchConnections"
    )
    """Consists of list of OutboundCrossClusterSearchConnection matching the specified filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If more results are available and NextToken is present, make the next request to the same API with the received
    NextToken to paginate the remaining results."""


class DescribeOutboundCrossClusterSearchConnectionsResponseDict(TypedDict):
    cross_cluster_search_connections: NotRequired[list[OutboundCrossClusterSearchConnectionDict]]
    next_token: NotRequired[str]
