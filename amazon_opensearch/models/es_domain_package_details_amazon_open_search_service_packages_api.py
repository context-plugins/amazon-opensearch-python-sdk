from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.domain_package_status_es_domain_package_details import DomainPackageStatusEsDomainPackageDetailsOrStr
from .enums.package_type_without_zipplugin import PackageTypeWithoutZippluginOrStr
from .es_error_details import EsErrorDetails, EsErrorDetailsDict


class EsDomainPackageDetailsAmazonOpenSearchServicePackagesApi(SdkBaseModel):
    package_id: Optional[str] = Field(default=UNSET, alias="PackageID")
    """Internal ID of the package."""

    package_name: Optional[str] = Field(default=UNSET, alias="PackageName")
    """User specified name of the package."""

    package_type: Optional[PackageTypeWithoutZippluginOrStr] = Field(default=UNSET, alias="PackageType")
    """Currently supports only TXT-DICTIONARY."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdated")
    """Timestamp of the most-recent update to the association status."""

    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """Name of the domain you've associated a package with."""

    domain_package_status: Optional[DomainPackageStatusEsDomainPackageDetailsOrStr] = Field(
        default=UNSET, alias="DomainPackageStatus"
    )
    """State of the association. Values are ASSOCIATING/ASSOCIATION_FAILED/ACTIVE/DISSOCIATING/DISSOCIATION_FAILED."""

    package_version: Optional[str] = Field(default=UNSET, alias="PackageVersion")
    reference_path: Optional[str] = Field(default=UNSET, alias="ReferencePath")
    """The relative path on Amazon ES nodes, which can be used as synonym_path when the package is synonym file."""

    error_details: Optional[EsErrorDetails] = Field(default=UNSET, alias="ErrorDetails")


class EsDomainPackageDetailsAmazonOpenSearchServicePackagesApiDict(TypedDict):
    package_id: NotRequired[str]
    package_name: NotRequired[str]
    package_type: NotRequired[PackageTypeWithoutZippluginOrStr]
    last_updated: NotRequired[RFC3339DateTime]
    domain_name: NotRequired[str]
    domain_package_status: NotRequired[DomainPackageStatusEsDomainPackageDetailsOrStr]
    package_version: NotRequired[str]
    reference_path: NotRequired[str]
    error_details: NotRequired[EsErrorDetailsDict]
