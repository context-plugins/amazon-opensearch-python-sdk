from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aiml_options_output import AimlOptionsOutput, AimlOptionsOutputDict
from .option_status import OptionStatus, OptionStatusDict


class AimlOptionsStatus(SdkBaseModel):
    options: Optional[AimlOptionsOutput] = Field(default=UNSET, alias="Options")
    status: Optional[OptionStatus] = Field(default=UNSET, alias="Status")


class AimlOptionsStatusDict(TypedDict):
    options: NotRequired[AimlOptionsOutputDict]
    status: NotRequired[OptionStatusDict]
