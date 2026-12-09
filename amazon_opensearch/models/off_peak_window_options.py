from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .off_peak_window import OffPeakWindow, OffPeakWindowDict


class OffPeakWindowOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Whether to enable an off-peak window. This option is only available when modifying a domain created prior to
    February 16, 2023, not when creating a new domain. All domains created after this date have the off-peak window
    enabled by default. You can't disable the off-peak window after it's enabled for a domain."""

    off_peak_window: Optional[OffPeakWindow] = Field(default=UNSET, alias="OffPeakWindow")


class OffPeakWindowOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    off_peak_window: NotRequired[OffPeakWindowDict]
