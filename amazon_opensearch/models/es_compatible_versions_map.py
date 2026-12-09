from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsCompatibleVersionsMap(SdkBaseModel):
    source_version: Optional[str] = Field(default=UNSET, alias="SourceVersion")
    """The current version of Elasticsearch on which a domain is."""

    target_versions: Optional[list[str]] = Field(default=UNSET, alias="TargetVersions")


class EsCompatibleVersionsMapDict(TypedDict):
    source_version: NotRequired[str]
    target_versions: NotRequired[list[str]]
