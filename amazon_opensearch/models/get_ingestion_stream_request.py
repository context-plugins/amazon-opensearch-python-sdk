from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetIngestionStreamRequest(SdkBaseModel):
    collection_id: str = Field(alias="collectionId")
    """The unique identifier of the collection that the ingestion stream belongs to."""

    ingestion_stream_id: str = Field(alias="ingestionStreamId")
    """The unique identifier of the ingestion stream to retrieve."""


class GetIngestionStreamRequestDict(TypedDict):
    collection_id: str
    ingestion_stream_id: str
