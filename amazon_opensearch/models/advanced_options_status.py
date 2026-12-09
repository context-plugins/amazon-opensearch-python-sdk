from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .option_status import OptionStatus, OptionStatusDict


class AdvancedOptionsStatus(SdkBaseModel):
    options: dict[str, str] = Field(alias="Options")
    """The status of advanced options for the specified domain."""

    status: OptionStatus = Field(alias="Status")


class AdvancedOptionsStatusDict(TypedDict):
    options: dict[str, str]
    status: OptionStatusDict
