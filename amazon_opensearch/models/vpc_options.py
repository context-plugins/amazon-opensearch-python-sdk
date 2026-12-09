from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcOptions(SdkBaseModel):
    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """A list of subnet IDs associated with the VPC endpoints for the domain. If your domain uses multiple Availability
    Zones, you need to provide two subnet IDs, one per zone. Otherwise, provide only one."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The list of security group IDs associated with the VPC endpoints for the domain. If you do not provide a security
    group ID, OpenSearch Service uses the default security group for the VPC."""

    egress_enabled: Optional[bool] = Field(default=UNSET, alias="EgressEnabled")
    """Controls whether egress traffic from the domain is routed through the customer VPC. When true, outbound traffic
    flows through the VPC. When false, outbound traffic goes through the public internet."""


class VpcOptionsDict(TypedDict):
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    egress_enabled: NotRequired[bool]
