from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ingestion_job_summary import IngestionJobSummary, IngestionJobSummaryDict


class ListIngestionJobsResponse(SdkBaseModel):
    ingestion_job_summaries: Optional[list[IngestionJobSummary]] = Field(default=UNSET, alias="ingestionJobSummaries")
    """Summary information about each ingestion job."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""


class ListIngestionJobsResponseDict(TypedDict):
    ingestion_job_summaries: NotRequired[list[IngestionJobSummaryDict]]
    next_token: NotRequired[str]
