from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_domain_package_details import EsDomainPackageDetails, EsDomainPackageDetailsDict


class EsListDomainsForPackageResponse(SdkBaseModel):
    domain_package_details_list: Optional[list[EsDomainPackageDetails]] = Field(
        default=UNSET, alias="DomainPackageDetailsList"
    )
    """List of DomainPackageDetails objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class EsListDomainsForPackageResponseDict(TypedDict):
    domain_package_details_list: NotRequired[list[EsDomainPackageDetailsDict]]
    next_token: NotRequired[str]
