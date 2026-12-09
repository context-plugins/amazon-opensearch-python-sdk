from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key import KeyOrStr


class AppConfig(SdkBaseModel):
    key: Optional[KeyOrStr] = UNSET
    """The configuration item to set, such as the admin role for the OpenSearch application."""

    value: Optional[str] = UNSET
    """The value assigned to the configuration key, such as an IAM user ARN."""


class AppConfigDict(TypedDict):
    key: NotRequired[KeyOrStr]
    value: NotRequired[str]
