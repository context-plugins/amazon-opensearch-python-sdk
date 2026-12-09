from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_attachment_summary import DataSourceAttachmentSummary, DataSourceAttachmentSummaryDict


class ListDataSourceAttachmentsResponse(SdkBaseModel):
    attachments: Optional[list[DataSourceAttachmentSummary]] = UNSET
    """A list of data source attachment summaries for the specified application."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use in a subsequent call to retrieve the next set of results."""


class ListDataSourceAttachmentsResponseDict(TypedDict):
    attachments: NotRequired[list[DataSourceAttachmentSummaryDict]]
    next_token: NotRequired[str]
