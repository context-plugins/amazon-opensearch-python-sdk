from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .insight_field import InsightField, InsightFieldDict


class DescribeInsightDetailsResponse(SdkBaseModel):
    fields: list[InsightField] = Field(alias="Fields")
    """The list of fields that contain detailed information about the insight."""


class DescribeInsightDetailsResponseDict(TypedDict):
    fields: list[InsightFieldDict]
