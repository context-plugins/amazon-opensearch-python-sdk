from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .vpc_endpoint import VpcEndpoint, VpcEndpointDict


class CreateVpcEndpointResponse(SdkBaseModel):
    vpc_endpoint: VpcEndpoint = Field(alias="VpcEndpoint")


class CreateVpcEndpointResponseDict(TypedDict):
    vpc_endpoint: VpcEndpointDict
