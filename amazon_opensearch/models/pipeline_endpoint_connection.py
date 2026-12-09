from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_pipeline_endpoint_connection import StatusPipelineEndpointConnectionOrStr


class PipelineEndpointConnection(SdkBaseModel):
    pipeline_arn: Optional[str] = Field(default=UNSET, alias="PipelineArn")
    """The Amazon Resource Name (ARN) of the pipeline in the endpoint connection."""

    endpoint_id: Optional[str] = Field(default=UNSET, alias="EndpointId")
    """The unique identifier of the endpoint in the connection."""

    status: Optional[StatusPipelineEndpointConnectionOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the pipeline endpoint connection."""

    vpc_endpoint_owner: Optional[str] = Field(default=UNSET, alias="VpcEndpointOwner")
    """The Amazon Web Services account ID that owns the VPC endpoint used in this connection."""


class PipelineEndpointConnectionDict(TypedDict):
    pipeline_arn: NotRequired[str]
    endpoint_id: NotRequired[str]
    status: NotRequired[StatusPipelineEndpointConnectionOrStr]
    vpc_endpoint_owner: NotRequired[str]
