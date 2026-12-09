from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_details import PackageDetails, PackageDetailsDict


class DeletePackageResponse(SdkBaseModel):
    package_details: Optional[PackageDetails] = Field(default=UNSET, alias="PackageDetails")


class DeletePackageResponseDict(TypedDict):
    package_details: NotRequired[PackageDetailsDict]
