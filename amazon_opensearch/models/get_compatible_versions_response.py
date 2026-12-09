from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compatible_versions_map import CompatibleVersionsMap, CompatibleVersionsMapDict


class GetCompatibleVersionsResponse(SdkBaseModel):
    compatible_versions: Optional[list[CompatibleVersionsMap]] = Field(default=UNSET, alias="CompatibleVersions")
    """A map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to."""


class GetCompatibleVersionsResponseDict(TypedDict):
    compatible_versions: NotRequired[list[CompatibleVersionsMapDict]]
