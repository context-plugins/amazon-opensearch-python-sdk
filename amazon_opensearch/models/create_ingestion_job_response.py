from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ingestion_job_detail import IngestionJobDetail, IngestionJobDetailDict


class CreateIngestionJobResponse(SdkBaseModel):
    ingestion_job_detail: Optional[IngestionJobDetail] = Field(default=UNSET, alias="ingestionJobDetail")


class CreateIngestionJobResponseDict(TypedDict):
    ingestion_job_detail: NotRequired[IngestionJobDetailDict]
