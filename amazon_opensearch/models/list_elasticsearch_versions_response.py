from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListElasticsearchVersionsResponse(SdkBaseModel):
    elasticsearch_versions: Optional[list[str]] = Field(default=UNSET, alias="ElasticsearchVersions")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class ListElasticsearchVersionsResponseDict(TypedDict):
    elasticsearch_versions: NotRequired[list[str]]
    next_token: NotRequired[str]
