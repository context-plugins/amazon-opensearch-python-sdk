from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class Tags202111Request(SdkBaseModel):
    arn: str = Field(alias="ARN")
    """Amazon Resource Name (ARN) for the OpenSearch Service domain, data source, or application to which you want to
    attach resource tags."""

    tag_list: list[TagModel] = Field(alias="TagList")
    """List of resource tags."""


class Tags202111RequestDict(TypedDict):
    arn: str
    tag_list: list[TagModelDict]
