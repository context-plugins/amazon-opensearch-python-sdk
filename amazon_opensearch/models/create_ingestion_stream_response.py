from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ingestion_stream_detail import IngestionStreamDetail, IngestionStreamDetailDict


class CreateIngestionStreamResponse(SdkBaseModel):
    ingestion_stream_detail: Optional[IngestionStreamDetail] = Field(default=UNSET, alias="ingestionStreamDetail")


class CreateIngestionStreamResponseDict(TypedDict):
    ingestion_stream_detail: NotRequired[IngestionStreamDetailDict]
