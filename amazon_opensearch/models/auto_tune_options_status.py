from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_tune_options import AutoTuneOptions, AutoTuneOptionsDict
from .auto_tune_status import AutoTuneStatus, AutoTuneStatusDict


class AutoTuneOptionsStatus(SdkBaseModel):
    options: Optional[AutoTuneOptions] = Field(default=UNSET, alias="Options")
    status: Optional[AutoTuneStatus] = Field(default=UNSET, alias="Status")


class AutoTuneOptionsStatusDict(TypedDict):
    options: NotRequired[AutoTuneOptionsDict]
    status: NotRequired[AutoTuneStatusDict]
