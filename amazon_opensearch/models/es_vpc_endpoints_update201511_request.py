from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .es_vpc_options import EsVpcOptions, EsVpcOptionsDict


class EsVpcEndpointsUpdate201511Request(SdkBaseModel):
    vpc_endpoint_id: str = Field(alias="VpcEndpointId")
    """Unique identifier of the VPC endpoint to be updated."""

    vpc_options: EsVpcOptions = Field(alias="VpcOptions")


class EsVpcEndpointsUpdate201511RequestDict(TypedDict):
    vpc_endpoint_id: str
    vpc_options: EsVpcOptionsDict
