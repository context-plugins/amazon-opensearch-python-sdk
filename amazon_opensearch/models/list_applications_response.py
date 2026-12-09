from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_summary import ApplicationSummary, ApplicationSummaryDict


class ListApplicationsResponse(SdkBaseModel):
    application_summaries: Optional[list[ApplicationSummary]] = Field(default=UNSET, alias="ApplicationSummaries")
    """Summarizes OpenSearch applications, including ID, ARN, name, endpoint, status, creation time, and last update
    time."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListApplicationsResponseDict(TypedDict):
    application_summaries: NotRequired[list[ApplicationSummaryDict]]
    next_token: NotRequired[str]
