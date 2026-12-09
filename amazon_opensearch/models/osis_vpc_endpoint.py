from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_options_amazon_open_search_service_osis_api import (
    VpcOptionsAmazonOpenSearchServiceOsisApi,
    VpcOptionsAmazonOpenSearchServiceOsisApiDict,
)


class OsisVpcEndpoint(SdkBaseModel):
    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The unique identifier of the endpoint."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID for your VPC. Amazon Web Services PrivateLink generates this value when you create a VPC."""

    vpc_options: Optional[VpcOptionsAmazonOpenSearchServiceOsisApi] = Field(default=UNSET, alias="VpcOptions")


class OsisVpcEndpointDict(TypedDict):
    vpc_endpoint_id: NotRequired[str]
    vpc_id: NotRequired[str]
    vpc_options: NotRequired[VpcOptionsAmazonOpenSearchServiceOsisApiDict]
