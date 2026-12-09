from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aoss_tag import AossTag, AossTagDict
from .collection_group_capacity_limits import CollectionGroupCapacityLimits, CollectionGroupCapacityLimitsDict
from .current_capacity import CurrentCapacity, CurrentCapacityDict


class CollectionGroupDetail(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the collection group."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the collection group."""

    name: Optional[str] = UNSET
    """The name of the collection group."""

    standby_replicas: Optional[str] = Field(default=UNSET, alias="standbyReplicas")
    """Indicates whether standby replicas are used for the collection group."""

    description: Optional[str] = UNSET
    """The description of the collection group."""

    tags: Optional[list[AossTag]] = UNSET
    """A map of key-value pairs associated with the collection group."""

    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The Epoch time when the collection group was created."""

    capacity_limits: Optional[CollectionGroupCapacityLimits] = Field(default=UNSET, alias="capacityLimits")
    current_capacity: Optional[CurrentCapacity] = Field(default=UNSET, alias="currentCapacity")
    number_of_collections: Optional[int] = Field(default=UNSET, alias="numberOfCollections")
    """The number of collections associated with the collection group."""

    generation: Optional[str] = UNSET
    """The generation of Amazon OpenSearch Serverless for the collection group."""


class CollectionGroupDetailDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    standby_replicas: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[list[AossTagDict]]
    created_date: NotRequired[int]
    capacity_limits: NotRequired[CollectionGroupCapacityLimitsDict]
    current_capacity: NotRequired[CurrentCapacityDict]
    number_of_collections: NotRequired[int]
    generation: NotRequired[str]
