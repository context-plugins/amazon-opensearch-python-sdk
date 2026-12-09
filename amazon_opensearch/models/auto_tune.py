from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_tune_details import AutoTuneDetails, AutoTuneDetailsDict
from .enums.auto_tune_type import AutoTuneTypeOrStr


class AutoTune(SdkBaseModel):
    auto_tune_type: Optional[AutoTuneTypeOrStr] = Field(default=UNSET, alias="AutoTuneType")
    """The type of Auto-Tune action."""

    auto_tune_details: Optional[AutoTuneDetails] = Field(default=UNSET, alias="AutoTuneDetails")


class AutoTuneDict(TypedDict):
    auto_tune_type: NotRequired[AutoTuneTypeOrStr]
    auto_tune_details: NotRequired[AutoTuneDetailsDict]
