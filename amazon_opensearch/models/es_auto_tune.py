from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_tune_details import AutoTuneDetails, AutoTuneDetailsDict
from .enums.auto_tune_type_es_auto_tune import AutoTuneTypeEsAutoTuneOrStr


class EsAutoTune(SdkBaseModel):
    auto_tune_type: Optional[AutoTuneTypeEsAutoTuneOrStr] = Field(default=UNSET, alias="AutoTuneType")
    """Specifies Auto-Tune type. Valid value is SCHEDULED_ACTION."""

    auto_tune_details: Optional[AutoTuneDetails] = Field(default=UNSET, alias="AutoTuneDetails")


class EsAutoTuneDict(TypedDict):
    auto_tune_type: NotRequired[AutoTuneTypeEsAutoTuneOrStr]
    auto_tune_details: NotRequired[AutoTuneDetailsDict]
