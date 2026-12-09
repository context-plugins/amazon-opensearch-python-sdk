from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_package_details import DomainPackageDetails, DomainPackageDetailsDict


class ListPackagesForDomainResponse(SdkBaseModel):
    domain_package_details_list: Optional[list[DomainPackageDetails]] = Field(
        default=UNSET, alias="DomainPackageDetailsList"
    )
    """List of all packages associated with a domain."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class ListPackagesForDomainResponseDict(TypedDict):
    domain_package_details_list: NotRequired[list[DomainPackageDetailsDict]]
    next_token: NotRequired[str]
