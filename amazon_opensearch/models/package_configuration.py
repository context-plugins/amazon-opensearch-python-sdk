from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.configuration_requirement import ConfigurationRequirementOrStr
from .enums.license_requirement import LicenseRequirementOrStr


class PackageConfiguration(SdkBaseModel):
    license_requirement: LicenseRequirementOrStr = Field(alias="LicenseRequirement")
    """The license requirements for the package."""

    license_filepath: Optional[str] = Field(default=UNSET, alias="LicenseFilepath")
    """The relative file path for the license associated with the package."""

    configuration_requirement: ConfigurationRequirementOrStr = Field(alias="ConfigurationRequirement")
    """The configuration requirements for the package."""

    requires_restart_for_configuration_update: Optional[bool] = Field(
        default=UNSET, alias="RequiresRestartForConfigurationUpdate"
    )
    """This indicates whether a B/G deployment is required for updating the configuration that the plugin is
    prerequisite for."""


class PackageConfigurationDict(TypedDict):
    license_requirement: LicenseRequirementOrStr
    license_filepath: NotRequired[str]
    configuration_requirement: ConfigurationRequirementOrStr
    requires_restart_for_configuration_update: NotRequired[bool]
