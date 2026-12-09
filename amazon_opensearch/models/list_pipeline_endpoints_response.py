from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_endpoint import PipelineEndpoint, PipelineEndpointDict


class ListPipelineEndpointsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""

    pipeline_endpoints: Optional[list[PipelineEndpoint]] = Field(default=UNSET, alias="PipelineEndpoints")
    """A list of pipeline endpoints."""


class ListPipelineEndpointsResponseDict(TypedDict):
    next_token: NotRequired[str]
    pipeline_endpoints: NotRequired[list[PipelineEndpointDict]]
