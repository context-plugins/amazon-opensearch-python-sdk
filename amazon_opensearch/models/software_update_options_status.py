from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .option_status import OptionStatus, OptionStatusDict
from .software_update_options import SoftwareUpdateOptions, SoftwareUpdateOptionsDict


class SoftwareUpdateOptionsStatus(SdkBaseModel):
    options: Optional[SoftwareUpdateOptions] = Field(default=UNSET, alias="Options")
    status: Optional[OptionStatus] = Field(default=UNSET, alias="Status")


class SoftwareUpdateOptionsStatusDict(TypedDict):
    options: NotRequired[SoftwareUpdateOptionsDict]
    status: NotRequired[OptionStatusDict]
