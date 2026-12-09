from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutDefaultApplicationSettingResponse(SdkBaseModel):
    application_arn: Optional[str] = Field(default=UNSET, alias="applicationArn")


class PutDefaultApplicationSettingResponseDict(TypedDict):
    application_arn: NotRequired[str]
