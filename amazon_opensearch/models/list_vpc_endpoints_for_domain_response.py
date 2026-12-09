from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .vpc_endpoint_summary import VpcEndpointSummary, VpcEndpointSummaryDict


class ListVpcEndpointsForDomainResponse(SdkBaseModel):
    vpc_endpoint_summary_list: list[VpcEndpointSummary] = Field(alias="VpcEndpointSummaryList")
    """Information about each endpoint associated with the domain."""

    next_token: str = Field(alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class ListVpcEndpointsForDomainResponseDict(TypedDict):
    vpc_endpoint_summary_list: list[VpcEndpointSummaryDict]
    next_token: str
