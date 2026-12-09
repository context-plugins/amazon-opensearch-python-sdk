from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .advanced_security_options import AdvancedSecurityOptions, AdvancedSecurityOptionsDict
from .option_status import OptionStatus, OptionStatusDict


class AdvancedSecurityOptionsStatus(SdkBaseModel):
    options: AdvancedSecurityOptions = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class AdvancedSecurityOptionsStatusDict(TypedDict):
    options: AdvancedSecurityOptionsDict
    status: OptionStatusDict
