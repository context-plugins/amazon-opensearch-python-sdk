from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sort_order import SortOrderOrStr
from .insight_entity import InsightEntity, InsightEntityDict
from .insight_time_range import InsightTimeRange, InsightTimeRangeDict


class OpensearchInsights202111Request(SdkBaseModel):
    entity: InsightEntity = Field(alias="Entity")
    time_range: Optional[InsightTimeRange] = Field(default=UNSET, alias="TimeRange")
    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="SortOrder")
    """The sort order for the results. Possible values are ASC (ascending) and DESC (descending)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional parameter that specifies the maximum number of results to return. You can use NextToken to get the
    next page of results. Valid values are 1 to 500."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If your initial ListInsights operation returns a NextToken, include the returned NextToken in subsequent
    ListInsights operations to retrieve the next page of results."""


class OpensearchInsights202111RequestDict(TypedDict):
    entity: InsightEntityDict
    time_range: NotRequired[InsightTimeRangeDict]
    sort_order: NotRequired[SortOrderOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
