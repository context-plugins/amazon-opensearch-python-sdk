from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetIngestionJobRequest(SdkBaseModel):
    collection_id: str = Field(alias="collectionId")
    """The unique identifier of the collection that the ingestion job belongs to."""

    ingestion_job_id: str = Field(alias="ingestionJobId")
    """The unique identifier of the ingestion job to retrieve."""


class GetIngestionJobRequestDict(TypedDict):
    collection_id: str
    ingestion_job_id: str
