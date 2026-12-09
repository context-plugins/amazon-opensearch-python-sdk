from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_instance import ReservedInstance, ReservedInstanceDict


class DescribeReservedInstancesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""

    reserved_instances: Optional[list[ReservedInstance]] = Field(default=UNSET, alias="ReservedInstances")
    """List of Reserved Instances in the current Region."""


class DescribeReservedInstancesResponseDict(TypedDict):
    next_token: NotRequired[str]
    reserved_instances: NotRequired[list[ReservedInstanceDict]]
