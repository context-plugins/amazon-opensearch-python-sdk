from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDefaultApplicationSettingResponse(SdkBaseModel):
    application_arn: Optional[str] = Field(default=UNSET, alias="applicationArn")


class GetDefaultApplicationSettingResponseDict(TypedDict):
    application_arn: NotRequired[str]
