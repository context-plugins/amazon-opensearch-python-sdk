from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_configuration import PackageConfiguration, PackageConfigurationDict
from .package_encryption_options import PackageEncryptionOptions, PackageEncryptionOptionsDict
from .package_source import PackageSource, PackageSourceDict


class PackagesUpdate202111Request(SdkBaseModel):
    package_id: str = Field(alias="PackageID")
    """The unique identifier for the package."""

    package_source: PackageSource = Field(alias="PackageSource")
    package_description: Optional[str] = Field(default=UNSET, alias="PackageDescription")
    """A new description of the package."""

    commit_message: Optional[str] = Field(default=UNSET, alias="CommitMessage")
    """Commit message for the updated file, which is shown as part of GetPackageVersionHistoryResponse."""

    package_configuration: Optional[PackageConfiguration] = Field(default=UNSET, alias="PackageConfiguration")
    package_encryption_options: Optional[PackageEncryptionOptions] = Field(
        default=UNSET, alias="PackageEncryptionOptions"
    )


class PackagesUpdate202111RequestDict(TypedDict):
    package_id: str
    package_source: PackageSourceDict
    package_description: NotRequired[str]
    commit_message: NotRequired[str]
    package_configuration: NotRequired[PackageConfigurationDict]
    package_encryption_options: NotRequired[PackageEncryptionOptionsDict]
