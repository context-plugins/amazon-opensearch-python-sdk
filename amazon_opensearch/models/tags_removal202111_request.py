from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRemoval202111Request(SdkBaseModel):
    arn: str = Field(alias="ARN")
    """The Amazon Resource Name (ARN) of the domain, data source, or application from which you want to delete the
    specified tags."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The list of tag keys to remove from the domain, data source, or application."""


class TagsRemoval202111RequestDict(TypedDict):
    arn: str
    tag_keys: list[str]
