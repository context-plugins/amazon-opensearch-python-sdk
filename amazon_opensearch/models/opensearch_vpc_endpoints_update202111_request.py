from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .vpc_options import VpcOptions, VpcOptionsDict


class OpensearchVpcEndpointsUpdate202111Request(SdkBaseModel):
    vpc_endpoint_id: str = Field(alias="VpcEndpointId")
    """The unique identifier of the endpoint."""

    vpc_options: VpcOptions = Field(alias="VpcOptions")


class OpensearchVpcEndpointsUpdate202111RequestDict(TypedDict):
    vpc_endpoint_id: str
    vpc_options: VpcOptionsDict
