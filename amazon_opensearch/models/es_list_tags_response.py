from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_tag import EsTag, EsTagDict


class EsListTagsResponse(SdkBaseModel):
    tag_list: Optional[list[EsTag]] = Field(default=UNSET, alias="TagList")
    """List of Tag for the requested Elasticsearch domain."""


class EsListTagsResponseDict(TypedDict):
    tag_list: NotRequired[list[EsTagDict]]
