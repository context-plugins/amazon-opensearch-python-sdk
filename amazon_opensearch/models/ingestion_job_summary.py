from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IngestionJobSummary(SdkBaseModel):
    ingestion_job_id: Optional[str] = Field(default=UNSET, alias="ingestionJobId")
    """The unique identifier of the ingestion job."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the ingestion job."""

    ingestion_job_name: Optional[str] = Field(default=UNSET, alias="ingestionJobName")
    """The name of the ingestion job."""

    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the index that documents are ingested into."""

    status: Optional[str] = UNSET
    """The current lifecycle status of the ingestion job."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The date and time when the ingestion job was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The date and time when the ingestion job was last updated."""


class IngestionJobSummaryDict(TypedDict):
    ingestion_job_id: NotRequired[str]
    arn: NotRequired[str]
    ingestion_job_name: NotRequired[str]
    index_name: NotRequired[str]
    status: NotRequired[str]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
