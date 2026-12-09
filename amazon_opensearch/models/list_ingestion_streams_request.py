from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListIngestionStreamsRequest(SdkBaseModel):
    collection_id: str = Field(alias="collectionId")
    """The unique identifier of the collection to list ingestion streams for."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If your initial ListIngestionStreams operation returns a nextToken, you can include the returned nextToken in
    subsequent ListIngestionStreams operations, which returns results in the next page."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return. Valid values are 1–100. If you don't specify a value, the default is
    100. You can use nextToken to get the next page of results. A response can contain fewer results than maxResults, or
    no results, and still include a nextToken. To retrieve all results, continue to make the call with the returned
    nextToken until no nextToken is returned."""


class ListIngestionStreamsRequestDict(TypedDict):
    collection_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
