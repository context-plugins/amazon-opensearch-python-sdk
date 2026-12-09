from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipelineEndpointVpcOptions(SdkBaseModel):
    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """A list of subnet IDs where the pipeline endpoint network interfaces are created."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """A list of security group IDs that control network access to the pipeline endpoint."""


class PipelineEndpointVpcOptionsDict(TypedDict):
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
