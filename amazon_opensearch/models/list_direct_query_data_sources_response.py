from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .direct_query_data_source import DirectQueryDataSource, DirectQueryDataSourceDict


class ListDirectQueryDataSourcesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    direct_query_data_sources: Optional[list[DirectQueryDataSource]] = Field(
        default=UNSET, alias="DirectQueryDataSources"
    )
    """A list of the direct query data sources that are returned by the ListDirectQueryDataSources API operation."""


class ListDirectQueryDataSourcesResponseDict(TypedDict):
    next_token: NotRequired[str]
    direct_query_data_sources: NotRequired[list[DirectQueryDataSourceDict]]
