from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompatibleVersionsMap(SdkBaseModel):
    source_version: Optional[str] = Field(default=UNSET, alias="SourceVersion")
    """The current version that the OpenSearch Service domain is running."""

    target_versions: Optional[list[str]] = Field(default=UNSET, alias="TargetVersions")
    """The possible versions that you can upgrade the domain to."""


class CompatibleVersionsMapDict(TypedDict):
    source_version: NotRequired[str]
    target_versions: NotRequired[list[str]]
