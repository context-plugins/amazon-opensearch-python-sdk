from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collection_group_capacity_limits import CollectionGroupCapacityLimits, CollectionGroupCapacityLimitsDict


class CollectionGroupSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the collection group."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the collection group."""

    name: Optional[str] = UNSET
    """The name of the collection group."""

    number_of_collections: Optional[int] = Field(default=UNSET, alias="numberOfCollections")
    """The number of collections within the collection group."""

    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The Epoch time when the collection group was created."""

    capacity_limits: Optional[CollectionGroupCapacityLimits] = Field(default=UNSET, alias="capacityLimits")
    generation: Optional[str] = UNSET
    """The generation of Amazon OpenSearch Serverless for the collection group."""


class CollectionGroupSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    number_of_collections: NotRequired[int]
    created_date: NotRequired[int]
    capacity_limits: NotRequired[CollectionGroupCapacityLimitsDict]
    generation: NotRequired[str]
