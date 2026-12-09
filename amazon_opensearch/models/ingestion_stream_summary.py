from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IngestionStreamSummary(SdkBaseModel):
    ingestion_stream_id: Optional[str] = Field(default=UNSET, alias="ingestionStreamId")
    """The unique identifier of the ingestion stream."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the ingestion stream."""

    ingestion_stream_name: Optional[str] = Field(default=UNSET, alias="ingestionStreamName")
    """The name of the ingestion stream."""

    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the index that documents are ingested into."""

    status: Optional[str] = UNSET
    """The current lifecycle status of the ingestion stream."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The date and time when the ingestion stream was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The date and time when the ingestion stream was last updated."""


class IngestionStreamSummaryDict(TypedDict):
    ingestion_stream_id: NotRequired[str]
    arn: NotRequired[str]
    ingestion_stream_name: NotRequired[str]
    index_name: NotRequired[str]
    status: NotRequired[str]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
