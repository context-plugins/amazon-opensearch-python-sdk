from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_instance_offering import ReservedInstanceOffering, ReservedInstanceOfferingDict


class DescribeReservedInstanceOfferingsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""

    reserved_instance_offerings: Optional[list[ReservedInstanceOffering]] = Field(
        default=UNSET, alias="ReservedInstanceOfferings"
    )
    """List of Reserved Instance offerings."""


class DescribeReservedInstanceOfferingsResponseDict(TypedDict):
    next_token: NotRequired[str]
    reserved_instance_offerings: NotRequired[list[ReservedInstanceOfferingDict]]
