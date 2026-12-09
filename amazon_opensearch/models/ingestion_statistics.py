from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_statistics import S3Statistics, S3StatisticsDict


class IngestionStatistics(SdkBaseModel):
    s3: Optional[S3Statistics] = UNSET


class IngestionStatisticsDict(TypedDict):
    s3: NotRequired[S3StatisticsDict]
