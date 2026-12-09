from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .vpc_endpoint_summary import VpcEndpointSummary, VpcEndpointSummaryDict


class DeleteVpcEndpointResponse(SdkBaseModel):
    vpc_endpoint_summary: VpcEndpointSummary = Field(alias="VpcEndpointSummary")


class DeleteVpcEndpointResponseDict(TypedDict):
    vpc_endpoint_summary: VpcEndpointSummaryDict
