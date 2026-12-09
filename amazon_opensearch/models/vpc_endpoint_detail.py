from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcEndpointDetail(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the endpoint."""

    name: Optional[str] = UNSET
    """The name of the endpoint."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    """The ID of the VPC from which you access OpenSearch Serverless."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The ID of the subnets from which you access OpenSearch Serverless."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The unique identifiers of the security groups that define the ports, protocols, and sources for inbound traffic
    that you are authorizing into your endpoint."""

    status: Optional[str] = UNSET
    """The current status of the endpoint."""

    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The date the endpoint was created."""

    failure_code: Optional[str] = Field(default=UNSET, alias="failureCode")
    """A failure code associated with the request."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """A message associated with the failure code."""


class VpcEndpointDetailDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    status: NotRequired[str]
    created_date: NotRequired[int]
    failure_code: NotRequired[str]
    failure_message: NotRequired[str]
