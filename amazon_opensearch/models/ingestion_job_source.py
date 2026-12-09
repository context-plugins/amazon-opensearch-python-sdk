from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .ingestion_job_s3_source import IngestionJobS3Source, IngestionJobS3SourceDict


class IngestionJobSource(SdkBaseModel):
    s3: IngestionJobS3Source


class IngestionJobSourceDict(TypedDict):
    s3: IngestionJobS3SourceDict
