from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteIngestionStreamRequest(SdkBaseModel):
    collection_id: str = Field(alias="collectionId")
    """The unique identifier of the collection that the ingestion stream belongs to."""

    ingestion_stream_id: str = Field(alias="ingestionStreamId")
    """The unique identifier of the ingestion stream to delete."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class DeleteIngestionStreamRequestDict(TypedDict):
    collection_id: str
    ingestion_stream_id: str
    client_token: NotRequired[str]
