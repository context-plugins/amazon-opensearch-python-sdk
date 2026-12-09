from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InsightTimeRange(SdkBaseModel):
    from_: int = Field(alias="From")
    """The start of the time range, in epoch milliseconds."""

    to: int = Field(alias="To")
    """The end of the time range, in epoch milliseconds."""


class InsightTimeRangeDict(TypedDict):
    from_: int
    to: int
