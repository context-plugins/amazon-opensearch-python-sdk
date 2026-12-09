from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_config import EncryptionConfig, EncryptionConfigDict
from .vector_options import VectorOptions, VectorOptionsDict


class UpdateCollectionRequest(SdkBaseModel):
    id: str
    """The unique identifier of the collection."""

    description: Optional[str] = UNSET
    """A description of the collection."""

    vector_options: Optional[VectorOptions] = Field(default=UNSET, alias="vectorOptions")
    deletion_protection: Optional[str] = Field(default=UNSET, alias="deletionProtection")
    """Indicates whether to enable or disable deletion protection for the collection. When set to ENABLED, the
    collection cannot be deleted."""

    encryption_config: Optional[EncryptionConfig] = Field(default=UNSET, alias="encryptionConfig")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class UpdateCollectionRequestDict(TypedDict):
    id: str
    description: NotRequired[str]
    vector_options: NotRequired[VectorOptionsDict]
    deletion_protection: NotRequired[str]
    encryption_config: NotRequired[EncryptionConfigDict]
    client_token: NotRequired[str]
