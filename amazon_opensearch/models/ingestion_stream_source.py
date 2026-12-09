from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .ingestion_stream_s3_source import IngestionStreamS3Source, IngestionStreamS3SourceDict


class IngestionStreamSource(SdkBaseModel):
    s3: IngestionStreamS3Source


class IngestionStreamSourceDict(TypedDict):
    s3: IngestionStreamS3SourceDict
