from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.options_use_case_status import OptionsUseCaseStatusOrStr
from .option_status import OptionStatus, OptionStatusDict


class UseCaseStatus(SdkBaseModel):
    options: OptionsUseCaseStatusOrStr = Field(alias="Options")
    """The use case configured for the domain."""

    status: OptionStatus = Field(alias="Status")


class UseCaseStatusDict(TypedDict):
    options: OptionsUseCaseStatusOrStr
    status: OptionStatusDict
