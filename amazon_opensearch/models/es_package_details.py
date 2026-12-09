from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.package_status_es_package_details import PackageStatusEsPackageDetailsOrStr
from .enums.package_type_without_zipplugin import PackageTypeWithoutZippluginOrStr
from .es_error_details import EsErrorDetails, EsErrorDetailsDict


class EsPackageDetails(SdkBaseModel):
    package_id: Optional[str] = Field(default=UNSET, alias="PackageID")
    """Internal ID of the package."""

    package_name: Optional[str] = Field(default=UNSET, alias="PackageName")
    """User specified name of the package."""

    package_type: Optional[PackageTypeWithoutZippluginOrStr] = Field(default=UNSET, alias="PackageType")
    """Currently supports only TXT-DICTIONARY."""

    package_description: Optional[str] = Field(default=UNSET, alias="PackageDescription")
    """User-specified description of the package."""

    package_status: Optional[PackageStatusEsPackageDetailsOrStr] = Field(default=UNSET, alias="PackageStatus")
    """Current state of the package. Values are COPYING/COPY_FAILED/AVAILABLE/DELETING/DELETE_FAILED"""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """Timestamp which tells creation date of the package."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    available_package_version: Optional[str] = Field(default=UNSET, alias="AvailablePackageVersion")
    error_details: Optional[EsErrorDetails] = Field(default=UNSET, alias="ErrorDetails")


class EsPackageDetailsDict(TypedDict):
    package_id: NotRequired[str]
    package_name: NotRequired[str]
    package_type: NotRequired[PackageTypeWithoutZippluginOrStr]
    package_description: NotRequired[str]
    package_status: NotRequired[PackageStatusEsPackageDetailsOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    available_package_version: NotRequired[str]
    error_details: NotRequired[EsErrorDetailsDict]
