from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .option_status import OptionStatus, OptionStatusDict
from .vpc_derived_info import VpcDerivedInfo, VpcDerivedInfoDict


class VpcDerivedInfoStatus(SdkBaseModel):
    options: VpcDerivedInfo = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class VpcDerivedInfoStatusDict(TypedDict):
    options: VpcDerivedInfoDict
    status: OptionStatusDict
