from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aoss_tag import AossTag, AossTagDict
from .ingestion_job_source import IngestionJobSource, IngestionJobSourceDict


class CreateIngestionJobRequest(SdkBaseModel):
    collection_id: str = Field(alias="collectionId")
    """The unique identifier of the collection to ingest data into."""

    ingestion_job_name: str = Field(alias="ingestionJobName")
    """The name of the ingestion job. The name must be unique within the collection."""

    index_name: str = Field(alias="indexName")
    """The name of the index to ingest documents into."""

    failure_index_name: Optional[str] = Field(default=UNSET, alias="failureIndexName")
    """The name of the index where documents that fail to be ingested are recorded."""

    source: IngestionJobSource
    tags: Optional[list[AossTag]] = UNSET
    """An arbitrary set of tags (key–value pairs) to associate with the ingestion job."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class CreateIngestionJobRequestDict(TypedDict):
    collection_id: str
    ingestion_job_name: str
    index_name: str
    failure_index_name: NotRequired[str]
    source: IngestionJobSourceDict
    tags: NotRequired[list[AossTagDict]]
    client_token: NotRequired[str]
