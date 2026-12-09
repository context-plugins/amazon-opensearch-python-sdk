from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vector_options import VectorOptions, VectorOptionsDict


class UpdateCollectionDetail(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the collection."""

    name: Optional[str] = UNSET
    """The name of the collection."""

    status: Optional[str] = UNSET
    """The current status of the collection."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The collection type."""

    description: Optional[str] = UNSET
    """The description of the collection."""

    vector_options: Optional[VectorOptions] = Field(default=UNSET, alias="vectorOptions")
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Key Management Service (Amazon Web Services KMS) key
    used to encrypt the collection."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the collection."""

    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The date and time when the collection was created."""

    last_modified_date: Optional[int] = Field(default=UNSET, alias="lastModifiedDate")
    """The date and time when the collection was last modified."""

    deletion_protection: Optional[str] = Field(default=UNSET, alias="deletionProtection")
    """Indicates whether deletion protection is ENABLED or DISABLED for the collection."""


class UpdateCollectionDetailDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    type_: NotRequired[str]
    description: NotRequired[str]
    vector_options: NotRequired[VectorOptionsDict]
    kms_key_arn: NotRequired[str]
    arn: NotRequired[str]
    created_date: NotRequired[int]
    last_modified_date: NotRequired[int]
    deletion_protection: NotRequired[str]
