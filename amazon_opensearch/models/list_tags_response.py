from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsResponse(SdkBaseModel):
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """List of resource tags associated with the specified domain, data source, or application."""


class ListTagsResponseDict(TypedDict):
    tag_list: NotRequired[list[TagModelDict]]
