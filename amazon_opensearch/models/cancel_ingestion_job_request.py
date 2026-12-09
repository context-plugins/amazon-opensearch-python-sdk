from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelIngestionJobRequest(SdkBaseModel):
    collection_id: str = Field(alias="collectionId")
    """The unique identifier of the collection that the ingestion job belongs to."""

    ingestion_job_id: str = Field(alias="ingestionJobId")
    """The unique identifier of the ingestion job to cancel."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class CancelIngestionJobRequestDict(TypedDict):
    collection_id: str
    ingestion_job_id: str
    client_token: NotRequired[str]
