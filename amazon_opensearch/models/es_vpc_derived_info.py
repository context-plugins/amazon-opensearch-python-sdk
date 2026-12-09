from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsVpcDerivedInfo(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="VPCId")
    """The VPC Id for the Elasticsearch domain. Exists only if the domain was created with VPCOptions."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """Specifies the subnets for VPC endpoint."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The availability zones for the Elasticsearch domain. Exists only if the domain was created with VPCOptions."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """Specifies the security groups for VPC endpoint."""


class EsVpcDerivedInfoDict(TypedDict):
    vpc_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    availability_zones: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
