from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service_name import ServiceNameOrStr


class ServiceVpcEndpoint(SdkBaseModel):
    service_name: Optional[ServiceNameOrStr] = Field(default=UNSET, alias="ServiceName")
    """The name of the service for which a VPC endpoint was created."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The unique identifier of the VPC endpoint that was created."""


class ServiceVpcEndpointDict(TypedDict):
    service_name: NotRequired[ServiceNameOrStr]
    vpc_endpoint_id: NotRequired[str]
