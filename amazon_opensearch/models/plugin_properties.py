from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PluginProperties(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the plugin."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the plugin."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the plugin."""

    class_name: Optional[str] = Field(default=UNSET, alias="ClassName")
    """The name of the class to load."""

    uncompressed_size_in_bytes: Optional[int] = Field(default=UNSET, alias="UncompressedSizeInBytes")
    """The uncompressed size of the plugin."""


class PluginPropertiesDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    version: NotRequired[str]
    class_name: NotRequired[str]
    uncompressed_size_in_bytes: NotRequired[int]
