from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_auto_tune_details import ScheduledAutoTuneDetails, ScheduledAutoTuneDetailsDict


class AutoTuneDetails(SdkBaseModel):
    scheduled_auto_tune_details: Optional[ScheduledAutoTuneDetails] = Field(
        default=UNSET, alias="ScheduledAutoTuneDetails"
    )


class AutoTuneDetailsDict(TypedDict):
    scheduled_auto_tune_details: NotRequired[ScheduledAutoTuneDetailsDict]
