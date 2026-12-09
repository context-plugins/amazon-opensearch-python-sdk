from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cognito_options import CognitoOptions, CognitoOptionsDict
from .option_status import OptionStatus, OptionStatusDict


class CognitoOptionsStatus(SdkBaseModel):
    options: CognitoOptions = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class CognitoOptionsStatusDict(TypedDict):
    options: CognitoOptionsDict
    status: OptionStatusDict
