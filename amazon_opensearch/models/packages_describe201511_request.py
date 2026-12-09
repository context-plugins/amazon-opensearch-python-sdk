from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_describe_packages_filter import EsDescribePackagesFilter, EsDescribePackagesFilterDict


class PackagesDescribe201511Request(SdkBaseModel):
    filters: Optional[list[EsDescribePackagesFilter]] = Field(default=UNSET, alias="Filters")
    """Only returns packages that match the DescribePackagesFilterList values."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Limits results to a maximum number of packages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided,
    returns results for the next page."""


class PackagesDescribe201511RequestDict(TypedDict):
    filters: NotRequired[list[EsDescribePackagesFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
