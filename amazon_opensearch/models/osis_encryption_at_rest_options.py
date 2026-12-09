from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OsisEncryptionAtRestOptions(SdkBaseModel):
    kms_key_arn: str = Field(alias="KmsKeyArn")
    """The ARN of the KMS key used to encrypt buffer data. By default, data is encrypted using an Amazon Web Services
    owned key."""


class OsisEncryptionAtRestOptionsDict(TypedDict):
    kms_key_arn: str
