from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ingestion_stream_summary import IngestionStreamSummary, IngestionStreamSummaryDict


class ListIngestionStreamsResponse(SdkBaseModel):
    ingestion_stream_summaries: Optional[list[IngestionStreamSummary]] = Field(
        default=UNSET, alias="ingestionStreamSummaries"
    )
    """Summary information about each ingestion stream."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""


class ListIngestionStreamsResponseDict(TypedDict):
    ingestion_stream_summaries: NotRequired[list[IngestionStreamSummaryDict]]
    next_token: NotRequired[str]
