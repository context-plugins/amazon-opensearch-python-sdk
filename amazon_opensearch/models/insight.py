from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.priority import PriorityOrStr
from .enums.status_insight import StatusInsightOrStr
from .enums.type_insight import TypeInsightOrStr


class Insight(SdkBaseModel):
    insight_id: Optional[str] = Field(default=UNSET, alias="InsightId")
    """The unique identifier of the insight."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the insight."""

    type_: Optional[TypeInsightOrStr] = Field(default=UNSET, alias="Type")
    """The type of the insight. Possible values are EVENT and RECOMMENDATION."""

    priority: Optional[PriorityOrStr] = Field(default=UNSET, alias="Priority")
    """The priority level of the insight. Possible values are CRITICAL, HIGH, MEDIUM, and LOW."""

    status: Optional[StatusInsightOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the insight. Possible values are ACTIVE, RESOLVED, and DISMISSED."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The timestamp when the insight was created, in epoch milliseconds."""

    update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateTime")
    """The timestamp when the insight was last updated, in epoch milliseconds."""

    is_experimental: Optional[bool] = Field(default=UNSET, alias="IsExperimental")
    """Indicates whether the insight is experimental."""


class InsightDict(TypedDict):
    insight_id: NotRequired[str]
    display_name: NotRequired[str]
    type_: NotRequired[TypeInsightOrStr]
    priority: NotRequired[PriorityOrStr]
    status: NotRequired[StatusInsightOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    update_time: NotRequired[RFC3339DateTime]
    is_experimental: NotRequired[bool]
