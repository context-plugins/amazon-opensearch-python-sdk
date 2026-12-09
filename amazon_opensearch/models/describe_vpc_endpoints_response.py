from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .vpc_endpoint import VpcEndpoint, VpcEndpointDict
from .vpc_endpoint_error import VpcEndpointError, VpcEndpointErrorDict


class DescribeVpcEndpointsResponse(SdkBaseModel):
    vpc_endpoints: list[VpcEndpoint] = Field(alias="VpcEndpoints")
    """Information about each requested VPC endpoint."""

    vpc_endpoint_errors: list[VpcEndpointError] = Field(alias="VpcEndpointErrors")
    """Any errors associated with the request."""


class DescribeVpcEndpointsResponseDict(TypedDict):
    vpc_endpoints: list[VpcEndpointDict]
    vpc_endpoint_errors: list[VpcEndpointErrorDict]
