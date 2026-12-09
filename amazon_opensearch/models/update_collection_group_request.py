from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collection_group_capacity_limits import CollectionGroupCapacityLimits, CollectionGroupCapacityLimitsDict


class UpdateCollectionGroupRequest(SdkBaseModel):
    id: str
    """The unique identifier of the collection group to update."""

    description: Optional[str] = UNSET
    """A new description for the collection group."""

    capacity_limits: Optional[CollectionGroupCapacityLimits] = Field(default=UNSET, alias="capacityLimits")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class UpdateCollectionGroupRequestDict(TypedDict):
    id: str
    description: NotRequired[str]
    capacity_limits: NotRequired[CollectionGroupCapacityLimitsDict]
    client_token: NotRequired[str]
