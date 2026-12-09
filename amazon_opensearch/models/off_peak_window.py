from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .window_start_time import WindowStartTime, WindowStartTimeDict


class OffPeakWindow(SdkBaseModel):
    window_start_time: Optional[WindowStartTime] = Field(default=UNSET, alias="WindowStartTime")


class OffPeakWindowDict(TypedDict):
    window_start_time: NotRequired[WindowStartTimeDict]
