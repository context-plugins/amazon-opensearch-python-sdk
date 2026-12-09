from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CollectionSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the collection."""

    name: Optional[str] = UNSET
    """The name of the collection."""

    status: Optional[str] = UNSET
    """The current status of the collection."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the collection."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the Amazon Web Services Key Management Service key used to encrypt the collection."""

    collection_group_name: Optional[str] = Field(default=UNSET, alias="collectionGroupName")
    """The name of the collection group that contains this collection."""


class CollectionSummaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    arn: NotRequired[str]
    kms_key_arn: NotRequired[str]
    collection_group_name: NotRequired[str]
