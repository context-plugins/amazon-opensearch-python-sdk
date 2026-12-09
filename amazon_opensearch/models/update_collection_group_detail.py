from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collection_group_capacity_limits import CollectionGroupCapacityLimits, CollectionGroupCapacityLimitsDict


class UpdateCollectionGroupDetail(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the collection group."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the collection group."""

    name: Optional[str] = UNSET
    """The name of the collection group."""

    description: Optional[str] = UNSET
    """The description of the collection group."""

    capacity_limits: Optional[CollectionGroupCapacityLimits] = Field(default=UNSET, alias="capacityLimits")
    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The Epoch time when the collection group was created."""

    last_modified_date: Optional[int] = Field(default=UNSET, alias="lastModifiedDate")
    """The date and time when the collection group was last modified."""

    generation: Optional[str] = UNSET
    """The generation of Amazon OpenSearch Serverless for the collection group."""


class UpdateCollectionGroupDetailDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    capacity_limits: NotRequired[CollectionGroupCapacityLimitsDict]
    created_date: NotRequired[int]
    last_modified_date: NotRequired[int]
    generation: NotRequired[str]
