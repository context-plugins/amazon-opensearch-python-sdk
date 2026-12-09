from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pipeline_endpoint_vpc_options import PipelineEndpointVpcOptions, PipelineEndpointVpcOptionsDict


class OsisCreatePipelineEndpoint202211Request(SdkBaseModel):
    pipeline_arn: str = Field(alias="PipelineArn")
    """The Amazon Resource Name (ARN) of the pipeline to create the endpoint for."""

    vpc_options: PipelineEndpointVpcOptions = Field(alias="VpcOptions")


class OsisCreatePipelineEndpoint202211RequestDict(TypedDict):
    pipeline_arn: str
    vpc_options: PipelineEndpointVpcOptionsDict
