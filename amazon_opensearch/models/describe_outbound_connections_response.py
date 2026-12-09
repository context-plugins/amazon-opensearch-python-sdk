from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .outbound_connection import OutboundConnection, OutboundConnectionDict


class DescribeOutboundConnectionsResponse(SdkBaseModel):
    connections: Optional[list[OutboundConnection]] = Field(default=UNSET, alias="Connections")
    """List of outbound connections that match the filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class DescribeOutboundConnectionsResponseDict(TypedDict):
    connections: NotRequired[list[OutboundConnectionDict]]
    next_token: NotRequired[str]
