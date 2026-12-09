from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchDefaultApplicationSetting202111Request(SdkBaseModel):
    application_arn: str = Field(alias="applicationArn")
    set_as_default: bool = Field(alias="setAsDefault")
    """Set to true to set the specified ARN as the default application. Set to false to clear the default
    application."""


class OpensearchDefaultApplicationSetting202111RequestDict(TypedDict):
    application_arn: str
    set_as_default: bool
