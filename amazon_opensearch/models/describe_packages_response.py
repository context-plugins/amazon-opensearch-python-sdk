from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_details import PackageDetails, PackageDetailsDict


class DescribePackagesResponse(SdkBaseModel):
    package_details_list: Optional[list[PackageDetails]] = Field(default=UNSET, alias="PackageDetailsList")
    """Basic information about a package."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class DescribePackagesResponseDict(TypedDict):
    package_details_list: NotRequired[list[PackageDetailsDict]]
    next_token: NotRequired[str]
