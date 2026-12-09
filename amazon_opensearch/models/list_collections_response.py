from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collection_summary import CollectionSummary, CollectionSummaryDict


class ListCollectionsResponse(SdkBaseModel):
    collection_summaries: Optional[list[CollectionSummary]] = Field(default=UNSET, alias="collectionSummaries")
    """Details about each collection."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""


class ListCollectionsResponseDict(TypedDict):
    collection_summaries: NotRequired[list[CollectionSummaryDict]]
    next_token: NotRequired[str]
