from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Statistics(SdkBaseModel):
    objects_discovered: Optional[int] = Field(default=UNSET, alias="objectsDiscovered")
    """The number of Amazon S3 objects discovered for ingestion."""

    objects_ingested: Optional[int] = Field(default=UNSET, alias="objectsIngested")
    """The number of Amazon S3 objects successfully ingested."""

    objects_failed: Optional[int] = Field(default=UNSET, alias="objectsFailed")
    """The number of Amazon S3 objects that failed to be ingested."""


class S3StatisticsDict(TypedDict):
    objects_discovered: NotRequired[int]
    objects_ingested: NotRequired[int]
    objects_failed: NotRequired[int]
