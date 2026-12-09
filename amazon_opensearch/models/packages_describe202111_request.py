from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_packages_filter import DescribePackagesFilter, DescribePackagesFilterDict


class PackagesDescribe202111Request(SdkBaseModel):
    filters: Optional[list[DescribePackagesFilter]] = Field(default=UNSET, alias="Filters")
    """Only returns packages that match the DescribePackagesFilterList values."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the
    next page of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If your initial DescribePackageFilters operation returns a nextToken, you can include the returned nextToken in
    subsequent DescribePackageFilters operations, which returns results in the next page."""


class PackagesDescribe202111RequestDict(TypedDict):
    filters: NotRequired[list[DescribePackagesFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
