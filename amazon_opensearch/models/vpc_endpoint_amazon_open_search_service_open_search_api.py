from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_createfailed import StatusCreatefailedOrStr
from .vpc_derived_info import VpcDerivedInfo, VpcDerivedInfoDict


class VpcEndpointAmazonOpenSearchServiceOpenSearchApi(SdkBaseModel):
    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The unique identifier of the endpoint."""

    vpc_endpoint_owner: Optional[str] = Field(default=UNSET, alias="VpcEndpointOwner")
    """The creator of the endpoint."""

    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainArn")
    """The Amazon Resource Name (ARN) of the domain associated with the endpoint."""

    vpc_options: Optional[VpcDerivedInfo] = Field(default=UNSET, alias="VpcOptions")
    status: Optional[StatusCreatefailedOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the endpoint."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """The connection endpoint ID for connecting to the domain."""


class VpcEndpointAmazonOpenSearchServiceOpenSearchApiDict(TypedDict):
    vpc_endpoint_id: NotRequired[str]
    vpc_endpoint_owner: NotRequired[str]
    domain_arn: NotRequired[str]
    vpc_options: NotRequired[VpcDerivedInfoDict]
    status: NotRequired[StatusCreatefailedOrStr]
    endpoint: NotRequired[str]
