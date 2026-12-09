from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_association_configuration import PackageAssociationConfiguration, PackageAssociationConfigurationDict


class PackagesAssociate202111Request(SdkBaseModel):
    prerequisite_package_id_list: Optional[list[str]] = Field(default=UNSET, alias="PrerequisitePackageIDList")
    """A list of package IDs that must be associated with the domain before the package specified in the request can be
    associated."""

    association_configuration: Optional[PackageAssociationConfiguration] = Field(
        default=UNSET, alias="AssociationConfiguration"
    )


class PackagesAssociate202111RequestDict(TypedDict):
    prerequisite_package_id_list: NotRequired[list[str]]
    association_configuration: NotRequired[PackageAssociationConfigurationDict]
