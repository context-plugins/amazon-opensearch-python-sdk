from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .vpc_endpoint_summary import VpcEndpointSummary, VpcEndpointSummaryDict


class EsListVpcEndpointsResponse(SdkBaseModel):
    vpc_endpoint_summary_list: list[VpcEndpointSummary] = Field(alias="VpcEndpointSummaryList")
    """Information about each endpoint."""

    next_token: str = Field(alias="NextToken")
    """Provides an identifier to allow retrieval of paginated results."""


class EsListVpcEndpointsResponseDict(TypedDict):
    vpc_endpoint_summary_list: list[VpcEndpointSummaryDict]
    next_token: str
