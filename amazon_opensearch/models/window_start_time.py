from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WindowStartTime(SdkBaseModel):
    hours: int = Field(alias="Hours")
    """The start hour of the window in Coordinated Universal Time (UTC), using 24-hour time. For example, 17 refers to
    5:00 P.M. UTC."""

    minutes: int = Field(alias="Minutes")
    """The start minute of the window, in UTC."""


class WindowStartTimeDict(TypedDict):
    hours: int
    minutes: int
