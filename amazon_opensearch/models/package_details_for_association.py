from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_association_configuration import PackageAssociationConfiguration, PackageAssociationConfigurationDict


class PackageDetailsForAssociation(SdkBaseModel):
    package_id: str = Field(alias="PackageID")
    """Internal ID of the package that you want to associate with a domain."""

    prerequisite_package_id_list: Optional[list[str]] = Field(default=UNSET, alias="PrerequisitePackageIDList")
    """List of package IDs that must be linked to the domain before or simultaneously with the package association."""

    association_configuration: Optional[PackageAssociationConfiguration] = Field(
        default=UNSET, alias="AssociationConfiguration"
    )


class PackageDetailsForAssociationDict(TypedDict):
    package_id: str
    prerequisite_package_id_list: NotRequired[list[str]]
    association_configuration: NotRequired[PackageAssociationConfigurationDict]
