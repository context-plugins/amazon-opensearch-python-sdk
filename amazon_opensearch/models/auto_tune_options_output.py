from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_auto_tune_status import StateAutoTuneStatusOrStr


class AutoTuneOptionsOutput(SdkBaseModel):
    state: Optional[StateAutoTuneStatusOrStr] = Field(default=UNSET, alias="State")
    """The current state of Auto-Tune on the domain."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """Any errors that occurred while enabling or disabling Auto-Tune."""

    use_off_peak_window: Optional[bool] = Field(default=UNSET, alias="UseOffPeakWindow")
    """Whether the domain's off-peak window will be used to deploy Auto-Tune changes rather than a maintenance
    schedule."""


class AutoTuneOptionsOutputDict(TypedDict):
    state: NotRequired[StateAutoTuneStatusOrStr]
    error_message: NotRequired[str]
    use_off_peak_window: NotRequired[bool]
