from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.thumbs import ThumbsOrStr
from .insight_feedback_entity import InsightFeedbackEntity, InsightFeedbackEntityDict


class OpensearchInsightFeedback202111Request(SdkBaseModel):
    entity: InsightFeedbackEntity = Field(alias="Entity")
    insight_id: str = Field(alias="InsightId")
    """The unique identifier of the insight for which to submit feedback."""

    thumbs: ThumbsOrStr = Field(alias="Thumbs")
    """The thumbs up or thumbs down feedback for the insight. Possible values are Up and Down."""

    feedback_text: Optional[str] = Field(default=UNSET, alias="FeedbackText")
    """Optional text feedback providing additional details about the insight. Maximum length is 1000 characters."""


class OpensearchInsightFeedback202111RequestDict(TypedDict):
    entity: InsightFeedbackEntityDict
    insight_id: str
    thumbs: ThumbsOrStr
    feedback_text: NotRequired[str]
