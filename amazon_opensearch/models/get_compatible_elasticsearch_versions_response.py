from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_compatible_versions_map import EsCompatibleVersionsMap, EsCompatibleVersionsMapDict


class GetCompatibleElasticsearchVersionsResponse(SdkBaseModel):
    compatible_elasticsearch_versions: Optional[list[EsCompatibleVersionsMap]] = Field(
        default=UNSET, alias="CompatibleElasticsearchVersions"
    )
    """A map of compatible Elasticsearch versions returned as part of the GetCompatibleElasticsearchVersions
    operation."""


class GetCompatibleElasticsearchVersionsResponseDict(TypedDict):
    compatible_elasticsearch_versions: NotRequired[list[EsCompatibleVersionsMapDict]]
