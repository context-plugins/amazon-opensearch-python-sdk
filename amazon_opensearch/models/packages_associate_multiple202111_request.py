from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .package_details_for_association import PackageDetailsForAssociation, PackageDetailsForAssociationDict


class PackagesAssociateMultiple202111Request(SdkBaseModel):
    package_list: list[PackageDetailsForAssociation] = Field(alias="PackageList")
    """A list of packages and their prerequisites to be associated with a domain."""

    domain_name: str = Field(alias="DomainName")


class PackagesAssociateMultiple202111RequestDict(TypedDict):
    package_list: list[PackageDetailsForAssociationDict]
    domain_name: str
