from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PackageEncryptionOptions(SdkBaseModel):
    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """KMS key ID for encrypting the package."""

    encryption_enabled: bool = Field(alias="EncryptionEnabled")
    """Whether encryption is enabled for the package."""


class PackageEncryptionOptionsDict(TypedDict):
    kms_key_identifier: NotRequired[str]
    encryption_enabled: bool
