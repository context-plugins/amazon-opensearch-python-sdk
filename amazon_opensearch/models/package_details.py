from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.package_status import PackageStatusOrStr
from .enums.package_type import PackageTypeOrStr
from .error_details import ErrorDetails, ErrorDetailsDict
from .package_configuration import PackageConfiguration, PackageConfigurationDict
from .package_encryption_options import PackageEncryptionOptions, PackageEncryptionOptionsDict
from .package_vending_options import PackageVendingOptions, PackageVendingOptionsDict
from .plugin_properties import PluginProperties, PluginPropertiesDict


class PackageDetails(SdkBaseModel):
    package_id: Optional[str] = Field(default=UNSET, alias="PackageID")
    """The unique identifier of the package."""

    package_name: Optional[str] = Field(default=UNSET, alias="PackageName")
    """The user-specified name of the package."""

    package_type: Optional[PackageTypeOrStr] = Field(default=UNSET, alias="PackageType")
    """The type of package."""

    package_description: Optional[str] = Field(default=UNSET, alias="PackageDescription")
    """User-specified description of the package."""

    package_status: Optional[PackageStatusOrStr] = Field(default=UNSET, alias="PackageStatus")
    """The current status of the package. The available options are AVAILABLE, COPYING, COPY_FAILED, VALIDATNG,
    VALIDATION_FAILED, DELETING, and DELETE_FAILED."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the package was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """Date and time when the package was last updated."""

    available_package_version: Optional[str] = Field(default=UNSET, alias="AvailablePackageVersion")
    """The package version."""

    error_details: Optional[ErrorDetails] = Field(default=UNSET, alias="ErrorDetails")
    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y. Defaults to the latest
    version of OpenSearch."""

    available_plugin_properties: Optional[PluginProperties] = Field(default=UNSET, alias="AvailablePluginProperties")
    available_package_configuration: Optional[PackageConfiguration] = Field(
        default=UNSET, alias="AvailablePackageConfiguration"
    )
    allow_listed_user_list: Optional[list[str]] = Field(default=UNSET, alias="AllowListedUserList")
    """A list of users who are allowed to view and associate the package. This field is only visible to the owner of a
    package."""

    package_owner: Optional[str] = Field(default=UNSET, alias="PackageOwner")
    """The owner of the package who is allowed to create and update a package and add users to the package scope."""

    package_vending_options: Optional[PackageVendingOptions] = Field(default=UNSET, alias="PackageVendingOptions")
    package_encryption_options: Optional[PackageEncryptionOptions] = Field(
        default=UNSET, alias="PackageEncryptionOptions"
    )


class PackageDetailsDict(TypedDict):
    package_id: NotRequired[str]
    package_name: NotRequired[str]
    package_type: NotRequired[PackageTypeOrStr]
    package_description: NotRequired[str]
    package_status: NotRequired[PackageStatusOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    available_package_version: NotRequired[str]
    error_details: NotRequired[ErrorDetailsDict]
    engine_version: NotRequired[str]
    available_plugin_properties: NotRequired[PluginPropertiesDict]
    available_package_configuration: NotRequired[PackageConfigurationDict]
    allow_listed_user_list: NotRequired[list[str]]
    package_owner: NotRequired[str]
    package_vending_options: NotRequired[PackageVendingOptionsDict]
    package_encryption_options: NotRequired[PackageEncryptionOptionsDict]
