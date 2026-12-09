from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OsisRevokePipelineEndpointConnections202211Request(SdkBaseModel):
    pipeline_arn: str = Field(alias="PipelineArn")
    """The Amazon Resource Name (ARN) of the pipeline from which to revoke endpoint connections."""

    endpoint_ids: list[str] = Field(alias="EndpointIds")
    """A list of endpoint IDs for which to revoke access to the pipeline."""


class OsisRevokePipelineEndpointConnections202211RequestDict(TypedDict):
    pipeline_arn: str
    endpoint_ids: list[str]
