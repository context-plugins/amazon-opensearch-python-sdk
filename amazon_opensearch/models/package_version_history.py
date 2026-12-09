from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .package_configuration import PackageConfiguration, PackageConfigurationDict
from .plugin_properties import PluginProperties, PluginPropertiesDict


class PackageVersionHistory(SdkBaseModel):
    package_version: Optional[str] = Field(default=UNSET, alias="PackageVersion")
    """The package version."""

    commit_message: Optional[str] = Field(default=UNSET, alias="CommitMessage")
    """A message associated with the package version when it was uploaded."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time when the package was created."""

    plugin_properties: Optional[PluginProperties] = Field(default=UNSET, alias="PluginProperties")
    package_configuration: Optional[PackageConfiguration] = Field(default=UNSET, alias="PackageConfiguration")


class PackageVersionHistoryDict(TypedDict):
    package_version: NotRequired[str]
    commit_message: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    plugin_properties: NotRequired[PluginPropertiesDict]
    package_configuration: NotRequired[PackageConfigurationDict]
