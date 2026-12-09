from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteIngestionStreamResponse(SdkBaseModel):
    ingestion_stream_id: Optional[str] = Field(default=UNSET, alias="ingestionStreamId")
    """The unique identifier of the deleted ingestion stream."""

    collection_id: Optional[str] = Field(default=UNSET, alias="collectionId")
    """The unique identifier of the collection that the ingestion stream belonged to."""

    ingestion_stream_name: Optional[str] = Field(default=UNSET, alias="ingestionStreamName")
    """The name of the deleted ingestion stream."""

    status: Optional[str] = UNSET
    """The current status of the ingestion stream."""


class DeleteIngestionStreamResponseDict(TypedDict):
    ingestion_stream_id: NotRequired[str]
    collection_id: NotRequired[str]
    ingestion_stream_name: NotRequired[str]
    status: NotRequired[str]
