from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_mode import EncryptionModeOrStr


class EncryptionAtRestOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True to enable encryption at rest."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The KMS key ID. Takes the form 1a2a3a4-1a2a-3a4a-5a6a-1a2a3a4a5a6a."""

    encryption_mode: Optional[EncryptionModeOrStr] = Field(default=UNSET, alias="EncryptionMode")
    """The type of encryption at rest applied to the domain's data. Valid values are DISK and NATIVE. DISK is the
    default and uses volume-level encryption. NATIVE uses engine-native, index-level encryption and requires encryption
    at rest to be enabled and OpenSearch version 3.3 or later. After the mode is set to NATIVE, it can't be changed back
    to DISK."""


class EncryptionAtRestOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    kms_key_id: NotRequired[str]
    encryption_mode: NotRequired[EncryptionModeOrStr]
