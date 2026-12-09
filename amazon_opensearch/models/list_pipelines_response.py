from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_summary import PipelineSummary, PipelineSummaryDict


class ListPipelinesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""

    pipelines: Optional[list[PipelineSummary]] = Field(default=UNSET, alias="Pipelines")
    """A list of all existing Data Prepper pipelines."""


class ListPipelinesResponseDict(TypedDict):
    next_token: NotRequired[str]
    pipelines: NotRequired[list[PipelineSummaryDict]]
