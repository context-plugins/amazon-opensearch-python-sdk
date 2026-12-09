from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_endpoint_connection import PipelineEndpointConnection, PipelineEndpointConnectionDict


class ListPipelineEndpointConnectionsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""

    pipeline_endpoint_connections: Optional[list[PipelineEndpointConnection]] = Field(
        default=UNSET, alias="PipelineEndpointConnections"
    )
    """A list of pipeline endpoint connections."""


class ListPipelineEndpointConnectionsResponseDict(TypedDict):
    next_token: NotRequired[str]
    pipeline_endpoint_connections: NotRequired[list[PipelineEndpointConnectionDict]]
