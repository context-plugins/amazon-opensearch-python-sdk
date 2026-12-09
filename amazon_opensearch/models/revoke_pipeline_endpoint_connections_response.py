from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RevokePipelineEndpointConnectionsResponse(SdkBaseModel):
    pipeline_arn: Optional[str] = Field(default=UNSET, alias="PipelineArn")
    """The Amazon Resource Name (ARN) of the pipeline from which endpoint connections were revoked."""


class RevokePipelineEndpointConnectionsResponseDict(TypedDict):
    pipeline_arn: NotRequired[str]
