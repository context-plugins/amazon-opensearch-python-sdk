from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.options_engine_mode_status import OptionsEngineModeStatusOrStr
from .option_status import OptionStatus, OptionStatusDict


class EngineModeStatus(SdkBaseModel):
    options: OptionsEngineModeStatusOrStr = Field(alias="Options")
    """The engine mode configured for the domain."""

    status: OptionStatus = Field(alias="Status")


class EngineModeStatusDict(TypedDict):
    options: OptionsEngineModeStatusOrStr
    status: OptionStatusDict
