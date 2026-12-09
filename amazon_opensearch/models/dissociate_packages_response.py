from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_package_details import DomainPackageDetails, DomainPackageDetailsDict


class DissociatePackagesResponse(SdkBaseModel):
    domain_package_details_list: Optional[list[DomainPackageDetails]] = Field(
        default=UNSET, alias="DomainPackageDetailsList"
    )
    """A list of package details for the packages that were dissociated from the domain."""


class DissociatePackagesResponseDict(TypedDict):
    domain_package_details_list: NotRequired[list[DomainPackageDetailsDict]]
