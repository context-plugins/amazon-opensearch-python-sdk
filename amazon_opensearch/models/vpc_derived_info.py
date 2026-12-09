from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcDerivedInfo(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="VPCId")
    """The ID for your VPC. Amazon VPC generates this value when you create a VPC."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """A list of subnet IDs associated with the VPC endpoints for the domain."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The list of Availability Zones associated with the VPC subnets."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The list of security group IDs associated with the VPC endpoints for the domain."""

    egress_enabled: Optional[bool] = Field(default=UNSET, alias="EgressEnabled")
    """Indicates whether egress traffic from the domain is routed through the customer VPC. When true, outbound traffic
    flows through the VPC. When false, outbound traffic goes through the public internet."""


class VpcDerivedInfoDict(TypedDict):
    vpc_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    availability_zones: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    egress_enabled: NotRequired[bool]
