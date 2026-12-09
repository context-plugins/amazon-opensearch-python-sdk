from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_insight_field import TypeInsightFieldOrStr


class InsightField(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the insight field."""

    type_: TypeInsightFieldOrStr = Field(alias="Type")
    """The type of the insight field. Possible values are text and metric."""

    value: str = Field(alias="Value")
    """The value of the insight field."""


class InsightFieldDict(TypedDict):
    name: str
    type_: TypeInsightFieldOrStr
    value: str
