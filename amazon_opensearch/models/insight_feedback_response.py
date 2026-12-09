from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_insight_feedback_response import StatusInsightFeedbackResponseOrStr


class InsightFeedbackResponse(SdkBaseModel):
    status: Optional[StatusInsightFeedbackResponseOrStr] = Field(default=UNSET, alias="Status")
    """The status of the feedback submission. Possible values are SUCCESS and ERROR."""


class InsightFeedbackResponseDict(TypedDict):
    status: NotRequired[StatusInsightFeedbackResponseOrStr]
