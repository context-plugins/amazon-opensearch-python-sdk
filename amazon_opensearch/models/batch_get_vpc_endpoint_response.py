from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_endpoint_detail import VpcEndpointDetail, VpcEndpointDetailDict
from .vpc_endpoint_error_detail import VpcEndpointErrorDetail, VpcEndpointErrorDetailDict


class BatchGetVpcEndpointResponse(SdkBaseModel):
    vpc_endpoint_details: Optional[list[VpcEndpointDetail]] = Field(default=UNSET, alias="vpcEndpointDetails")
    """Details about the specified VPC endpoint."""

    vpc_endpoint_error_details: Optional[list[VpcEndpointErrorDetail]] = Field(
        default=UNSET, alias="vpcEndpointErrorDetails"
    )
    """Error information for a failed request."""


class BatchGetVpcEndpointResponseDict(TypedDict):
    vpc_endpoint_details: NotRequired[list[VpcEndpointDetailDict]]
    vpc_endpoint_error_details: NotRequired[list[VpcEndpointErrorDetailDict]]
