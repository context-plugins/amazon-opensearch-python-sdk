from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .es_tag import EsTag, EsTagDict


class Tags201511Request(SdkBaseModel):
    arn: str = Field(alias="ARN")
    """Specify the ARN for which you want to add the tags."""

    tag_list: list[EsTag] = Field(alias="TagList")
    """List of Tag that need to be added for the Elasticsearch domain."""


class Tags201511RequestDict(TypedDict):
    arn: str
    tag_list: list[EsTagDict]
