from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collection_group_summary import CollectionGroupSummary, CollectionGroupSummaryDict


class ListCollectionGroupsResponse(SdkBaseModel):
    collection_group_summaries: Optional[list[CollectionGroupSummary]] = Field(
        default=UNSET, alias="collectionGroupSummaries"
    )
    """Details about each collection group."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""


class ListCollectionGroupsResponseDict(TypedDict):
    collection_group_summaries: NotRequired[list[CollectionGroupSummaryDict]]
    next_token: NotRequired[str]
