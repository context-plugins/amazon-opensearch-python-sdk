from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelIngestionJobResponse(SdkBaseModel):
    ingestion_job_id: Optional[str] = Field(default=UNSET, alias="ingestionJobId")
    """The unique identifier of the cancelled ingestion job."""

    collection_id: Optional[str] = Field(default=UNSET, alias="collectionId")
    """The unique identifier of the collection that the ingestion job belongs to."""

    ingestion_job_name: Optional[str] = Field(default=UNSET, alias="ingestionJobName")
    """The name of the cancelled ingestion job."""

    status: Optional[str] = UNSET
    """The current status of the ingestion job."""


class CancelIngestionJobResponseDict(TypedDict):
    ingestion_job_id: NotRequired[str]
    collection_id: NotRequired[str]
    ingestion_job_name: NotRequired[str]
    status: NotRequired[str]
