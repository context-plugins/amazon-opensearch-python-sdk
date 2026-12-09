from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .identity_center_options import IdentityCenterOptions, IdentityCenterOptionsDict
from .option_status import OptionStatus, OptionStatusDict


class IdentityCenterOptionsStatus(SdkBaseModel):
    options: IdentityCenterOptions = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class IdentityCenterOptionsStatusDict(TypedDict):
    options: IdentityCenterOptionsDict
    status: OptionStatusDict
