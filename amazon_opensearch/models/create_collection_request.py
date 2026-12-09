from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aoss_tag import AossTag, AossTagDict
from .encryption_config import EncryptionConfig, EncryptionConfigDict
from .vector_options import VectorOptions, VectorOptionsDict


class CreateCollectionRequest(SdkBaseModel):
    name: str
    """Name of the collection."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of collection."""

    description: Optional[str] = UNSET
    """Description of the collection."""

    tags: Optional[list[AossTag]] = UNSET
    """An arbitrary set of tags (key–value pairs) to associate with the OpenSearch Serverless collection."""

    standby_replicas: Optional[str] = Field(default=UNSET, alias="standbyReplicas")
    """Indicates whether standby replicas should be used for a collection."""

    vector_options: Optional[VectorOptions] = Field(default=UNSET, alias="vectorOptions")
    collection_group_name: Optional[str] = Field(default=UNSET, alias="collectionGroupName")
    """The name of the collection group to associate with the collection."""

    encryption_config: Optional[EncryptionConfig] = Field(default=UNSET, alias="encryptionConfig")
    deletion_protection: Optional[str] = Field(default=UNSET, alias="deletionProtection")
    """Indicates whether to enable deletion protection for the collection. When set to ENABLED, the collection cannot be
    deleted."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class CreateCollectionRequestDict(TypedDict):
    name: str
    type_: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[list[AossTagDict]]
    standby_replicas: NotRequired[str]
    vector_options: NotRequired[VectorOptionsDict]
    collection_group_name: NotRequired[str]
    encryption_config: NotRequired[EncryptionConfigDict]
    deletion_protection: NotRequired[str]
    client_token: NotRequired[str]
