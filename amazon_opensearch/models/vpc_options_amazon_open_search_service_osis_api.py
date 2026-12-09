from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.vpc_endpoint_management import VpcEndpointManagementOrStr
from .vpc_attachment_options import VpcAttachmentOptions, VpcAttachmentOptionsDict


class VpcOptionsAmazonOpenSearchServiceOsisApi(SdkBaseModel):
    subnet_ids: list[str] = Field(alias="SubnetIds")
    """A list of subnet IDs associated with the VPC endpoint."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """A list of security groups associated with the VPC endpoint."""

    vpc_attachment_options: Optional[VpcAttachmentOptions] = Field(default=UNSET, alias="VpcAttachmentOptions")
    vpc_endpoint_management: Optional[VpcEndpointManagementOrStr] = Field(default=UNSET, alias="VpcEndpointManagement")
    """Defines whether you or Amazon OpenSearch Ingestion service create and manage the VPC endpoint configured for the
    pipeline."""


class VpcOptionsAmazonOpenSearchServiceOsisApiDict(TypedDict):
    subnet_ids: list[str]
    security_group_ids: NotRequired[list[str]]
    vpc_attachment_options: NotRequired[VpcAttachmentOptionsDict]
    vpc_endpoint_management: NotRequired[VpcEndpointManagementOrStr]
