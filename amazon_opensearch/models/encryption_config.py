from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EncryptionConfig(SdkBaseModel):
    a_ws_owned_key: Optional[bool] = Field(default=UNSET, alias="aWSOwnedKey")
    """Indicates whether to use an Amazon Web Services-owned key for encryption."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the Amazon Web Services Key Management Service key used to encrypt the collection."""


class EncryptionConfigDict(TypedDict):
    a_ws_owned_key: NotRequired[bool]
    kms_key_arn: NotRequired[str]
