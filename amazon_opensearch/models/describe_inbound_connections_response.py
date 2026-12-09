from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inbound_connection import InboundConnection, InboundConnectionDict


class DescribeInboundConnectionsResponse(SdkBaseModel):
    connections: Optional[list[InboundConnection]] = Field(default=UNSET, alias="Connections")
    """List of inbound connections."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class DescribeInboundConnectionsResponseDict(TypedDict):
    connections: NotRequired[list[InboundConnectionDict]]
    next_token: NotRequired[str]
