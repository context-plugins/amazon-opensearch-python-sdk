from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.domain_package_status import DomainPackageStatusOrStr
from .enums.package_type import PackageTypeOrStr
from .error_details import ErrorDetails, ErrorDetailsDict
from .package_association_configuration import PackageAssociationConfiguration, PackageAssociationConfigurationDict


class DomainPackageDetails(SdkBaseModel):
    package_id: Optional[str] = Field(default=UNSET, alias="PackageID")
    """Internal ID of the package."""

    package_name: Optional[str] = Field(default=UNSET, alias="PackageName")
    """User-specified name of the package."""

    package_type: Optional[PackageTypeOrStr] = Field(default=UNSET, alias="PackageType")
    """The type of package."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdated")
    """Timestamp of the most recent update to the package association status."""

    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """Name of the domain that the package is associated with."""

    domain_package_status: Optional[DomainPackageStatusOrStr] = Field(default=UNSET, alias="DomainPackageStatus")
    """State of the association."""

    package_version: Optional[str] = Field(default=UNSET, alias="PackageVersion")
    """The current version of the package."""

    prerequisite_package_id_list: Optional[list[str]] = Field(default=UNSET, alias="PrerequisitePackageIDList")
    """A list of package IDs that must be associated with the domain before or with the package can be associated."""

    reference_path: Optional[str] = Field(default=UNSET, alias="ReferencePath")
    """The relative path of the package on the OpenSearch Service cluster nodes. This is synonym_path when the package
    is for synonym files."""

    error_details: Optional[ErrorDetails] = Field(default=UNSET, alias="ErrorDetails")
    association_configuration: Optional[PackageAssociationConfiguration] = Field(
        default=UNSET, alias="AssociationConfiguration"
    )


class DomainPackageDetailsDict(TypedDict):
    package_id: NotRequired[str]
    package_name: NotRequired[str]
    package_type: NotRequired[PackageTypeOrStr]
    last_updated: NotRequired[RFC3339DateTime]
    domain_name: NotRequired[str]
    domain_package_status: NotRequired[DomainPackageStatusOrStr]
    package_version: NotRequired[str]
    prerequisite_package_id_list: NotRequired[list[str]]
    reference_path: NotRequired[str]
    error_details: NotRequired[ErrorDetailsDict]
    association_configuration: NotRequired[PackageAssociationConfigurationDict]
