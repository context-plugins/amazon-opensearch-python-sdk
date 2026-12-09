from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insight import Insight, InsightDict


class ListInsightsResponse(SdkBaseModel):
    insights: Optional[list[Insight]] = Field(default=UNSET, alias="Insights")
    """The list of insights returned for the specified entity."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class ListInsightsResponseDict(TypedDict):
    insights: NotRequired[list[InsightDict]]
    next_token: NotRequired[str]
