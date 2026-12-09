from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsSnapshotOptions(SdkBaseModel):
    automated_snapshot_start_hour: Optional[int] = Field(default=UNSET, alias="AutomatedSnapshotStartHour")
    """Specifies the time, in UTC format, when the service takes a daily automated snapshot of the specified
    Elasticsearch domain. Default value is 0 hours."""


class EsSnapshotOptionsDict(TypedDict):
    automated_snapshot_start_hour: NotRequired[int]
