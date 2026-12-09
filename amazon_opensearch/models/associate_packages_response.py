from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_package_details import DomainPackageDetails, DomainPackageDetailsDict


class AssociatePackagesResponse(SdkBaseModel):
    domain_package_details_list: Optional[list[DomainPackageDetails]] = Field(
        default=UNSET, alias="DomainPackageDetailsList"
    )
    """List of information about packages that are associated with a domain."""


class AssociatePackagesResponseDict(TypedDict):
    domain_package_details_list: NotRequired[list[DomainPackageDetailsDict]]
