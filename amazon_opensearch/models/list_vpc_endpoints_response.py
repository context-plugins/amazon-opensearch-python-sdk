from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .vpc_endpoint_summary_amazon_open_search_service_open_search_api import (
    VpcEndpointSummaryAmazonOpenSearchServiceOpenSearchApi,
    VpcEndpointSummaryAmazonOpenSearchServiceOpenSearchApiDict,
)


class ListVpcEndpointsResponse(SdkBaseModel):
    vpc_endpoint_summary_list: list[VpcEndpointSummaryAmazonOpenSearchServiceOpenSearchApi] = Field(
        alias="VpcEndpointSummaryList"
    )
    """Information about each endpoint."""

    next_token: str = Field(alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class ListVpcEndpointsResponseDict(TypedDict):
    vpc_endpoint_summary_list: list[VpcEndpointSummaryAmazonOpenSearchServiceOpenSearchApiDict]
    next_token: str
