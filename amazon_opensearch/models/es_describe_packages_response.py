from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_package_details import EsPackageDetails, EsPackageDetailsDict


class EsDescribePackagesResponse(SdkBaseModel):
    package_details_list: Optional[list[EsPackageDetails]] = Field(default=UNSET, alias="PackageDetailsList")
    """List of PackageDetails objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class EsDescribePackagesResponseDict(TypedDict):
    package_details_list: NotRequired[list[EsPackageDetailsDict]]
    next_token: NotRequired[str]
