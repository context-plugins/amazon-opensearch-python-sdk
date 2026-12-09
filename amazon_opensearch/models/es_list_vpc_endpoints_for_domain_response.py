from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .vpc_endpoint_summary import VpcEndpointSummary, VpcEndpointSummaryDict


class EsListVpcEndpointsForDomainResponse(SdkBaseModel):
    vpc_endpoint_summary_list: list[VpcEndpointSummary] = Field(alias="VpcEndpointSummaryList")
    """Provides list of VpcEndpointSummary summarizing details of the VPC endpoints."""

    next_token: str = Field(alias="NextToken")
    """Information about each endpoint associated with the domain."""


class EsListVpcEndpointsForDomainResponseDict(TypedDict):
    vpc_endpoint_summary_list: list[VpcEndpointSummaryDict]
    next_token: str
