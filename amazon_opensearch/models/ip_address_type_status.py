from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.options import OptionsOrStr
from .option_status import OptionStatus, OptionStatusDict


class IpAddressTypeStatus(SdkBaseModel):
    options: OptionsOrStr = Field(alias="Options")
    """The IP address options for the domain."""

    status: OptionStatus = Field(alias="Status")


class IpAddressTypeStatusDict(TypedDict):
    options: OptionsOrStr
    status: OptionStatusDict
