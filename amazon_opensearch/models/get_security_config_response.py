from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_config_detail import SecurityConfigDetail, SecurityConfigDetailDict


class GetSecurityConfigResponse(SdkBaseModel):
    security_config_detail: Optional[SecurityConfigDetail] = Field(default=UNSET, alias="securityConfigDetail")


class GetSecurityConfigResponseDict(TypedDict):
    security_config_detail: NotRequired[SecurityConfigDetailDict]
