from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyStoreAccessOption(SdkBaseModel):
    key_access_role_arn: Optional[str] = Field(default=UNSET, alias="KeyAccessRoleArn")
    """Role ARN to access the KeyStore Key"""

    key_store_access_enabled: bool = Field(alias="KeyStoreAccessEnabled")
    """This indicates whether Key Store access is enabled"""


class KeyStoreAccessOptionDict(TypedDict):
    key_access_role_arn: NotRequired[str]
    key_store_access_enabled: bool
