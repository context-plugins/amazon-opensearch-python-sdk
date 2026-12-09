from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsEncryptionAtRestOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies the option to enable Encryption At Rest."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Specifies the KMS Key ID for Encryption At Rest options."""


class EsEncryptionAtRestOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    kms_key_id: NotRequired[str]
