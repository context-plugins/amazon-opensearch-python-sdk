from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inbound_cross_cluster_search_connection import (
    InboundCrossClusterSearchConnection,
    InboundCrossClusterSearchConnectionDict,
)


class DescribeInboundCrossClusterSearchConnectionsResponse(SdkBaseModel):
    cross_cluster_search_connections: Optional[list[InboundCrossClusterSearchConnection]] = Field(
        default=UNSET, alias="CrossClusterSearchConnections"
    )
    """Consists of list of InboundCrossClusterSearchConnection matching the specified filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If more results are available and NextToken is present, make the next request to the same API with the received
    NextToken to paginate the remaining results."""


class DescribeInboundCrossClusterSearchConnectionsResponseDict(TypedDict):
    cross_cluster_search_connections: NotRequired[list[InboundCrossClusterSearchConnectionDict]]
    next_token: NotRequired[str]
