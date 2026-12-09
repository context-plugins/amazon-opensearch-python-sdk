from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .off_peak_window_options import OffPeakWindowOptions, OffPeakWindowOptionsDict
from .option_status import OptionStatus, OptionStatusDict


class OffPeakWindowOptionsStatus(SdkBaseModel):
    options: Optional[OffPeakWindowOptions] = Field(default=UNSET, alias="Options")
    status: Optional[OptionStatus] = Field(default=UNSET, alias="Status")


class OffPeakWindowOptionsStatusDict(TypedDict):
    options: NotRequired[OffPeakWindowOptionsDict]
    status: NotRequired[OptionStatusDict]
