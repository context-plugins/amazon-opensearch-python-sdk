from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .ebs_options import EbsOptions, EbsOptionsDict
from .option_status import OptionStatus, OptionStatusDict


class EbsOptionsStatus(SdkBaseModel):
    options: EbsOptions = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class EbsOptionsStatusDict(TypedDict):
    options: EbsOptionsDict
    status: OptionStatusDict
