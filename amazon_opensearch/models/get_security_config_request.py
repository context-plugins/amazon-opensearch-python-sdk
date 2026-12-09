from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSecurityConfigRequest(SdkBaseModel):
    id: str
    """The unique identifier of the security configuration."""


class GetSecurityConfigRequestDict(TypedDict):
    id: str
