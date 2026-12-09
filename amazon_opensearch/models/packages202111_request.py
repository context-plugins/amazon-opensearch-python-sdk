from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.package_type import PackageTypeOrStr
from .package_configuration import PackageConfiguration, PackageConfigurationDict
from .package_encryption_options import PackageEncryptionOptions, PackageEncryptionOptionsDict
from .package_source import PackageSource, PackageSourceDict
from .package_vending_options import PackageVendingOptions, PackageVendingOptionsDict


class Packages202111Request(SdkBaseModel):
    package_name: str = Field(alias="PackageName")
    """Unique name for the package."""

    package_type: PackageTypeOrStr = Field(alias="PackageType")
    """The type of package."""

    package_description: Optional[str] = Field(default=UNSET, alias="PackageDescription")
    """Description of the package."""

    package_source: PackageSource = Field(alias="PackageSource")
    package_configuration: Optional[PackageConfiguration] = Field(default=UNSET, alias="PackageConfiguration")
    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version of the Amazon OpenSearch Service engine for which is compatible with the package. This can only be
    specified for package type ZIP-PLUGIN"""

    package_vending_options: Optional[PackageVendingOptions] = Field(default=UNSET, alias="PackageVendingOptions")
    package_encryption_options: Optional[PackageEncryptionOptions] = Field(
        default=UNSET, alias="PackageEncryptionOptions"
    )


class Packages202111RequestDict(TypedDict):
    package_name: str
    package_type: PackageTypeOrStr
    package_description: NotRequired[str]
    package_source: PackageSourceDict
    package_configuration: NotRequired[PackageConfigurationDict]
    engine_version: NotRequired[str]
    package_vending_options: NotRequired[PackageVendingOptionsDict]
    package_encryption_options: NotRequired[PackageEncryptionOptionsDict]
