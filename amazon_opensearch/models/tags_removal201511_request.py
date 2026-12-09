from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRemoval201511Request(SdkBaseModel):
    arn: str = Field(alias="ARN")
    """Specifies the ARN for the Elasticsearch domain from which you want to delete the specified tags."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """Specifies the TagKey list which you want to remove from the Elasticsearch domain."""


class TagsRemoval201511RequestDict(TypedDict):
    arn: str
    tag_keys: list[str]
