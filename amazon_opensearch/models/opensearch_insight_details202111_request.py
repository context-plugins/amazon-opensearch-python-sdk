from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insight_entity import InsightEntity, InsightEntityDict


class OpensearchInsightDetails202111Request(SdkBaseModel):
    entity: InsightEntity = Field(alias="Entity")
    insight_id: str = Field(alias="InsightId")
    """The unique identifier of the insight to describe."""

    show_html_content: Optional[bool] = Field(default=UNSET, alias="ShowHtmlContent")
    """Specifies whether to show response with HTML content in response or not."""


class OpensearchInsightDetails202111RequestDict(TypedDict):
    entity: InsightEntityDict
    insight_id: str
    show_html_content: NotRequired[bool]
