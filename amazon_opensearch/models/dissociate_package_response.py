from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_package_details import DomainPackageDetails, DomainPackageDetailsDict


class DissociatePackageResponse(SdkBaseModel):
    domain_package_details: Optional[DomainPackageDetails] = Field(default=UNSET, alias="DomainPackageDetails")


class DissociatePackageResponseDict(TypedDict):
    domain_package_details: NotRequired[DomainPackageDetailsDict]
