from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SnapshotOptions(SdkBaseModel):
    automated_snapshot_start_hour: Optional[int] = Field(default=UNSET, alias="AutomatedSnapshotStartHour")
    """The time, in UTC format, when OpenSearch Service takes a daily automated snapshot of the specified domain.
    Default is 0 hours."""


class SnapshotOptionsDict(TypedDict):
    automated_snapshot_start_hour: NotRequired[int]
