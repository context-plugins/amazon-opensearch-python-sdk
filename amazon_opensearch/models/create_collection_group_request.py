from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aoss_tag import AossTag, AossTagDict
from .collection_group_capacity_limits import CollectionGroupCapacityLimits, CollectionGroupCapacityLimitsDict


class CreateCollectionGroupRequest(SdkBaseModel):
    name: str
    """The name of the collection group."""

    standby_replicas: str = Field(alias="standbyReplicas")
    """Indicates whether standby replicas should be used for a collection group."""

    description: Optional[str] = UNSET
    """A description of the collection group."""

    tags: Optional[list[AossTag]] = UNSET
    """An arbitrary set of tags (key–value pairs) to associate with the OpenSearch Serverless collection group."""

    capacity_limits: Optional[CollectionGroupCapacityLimits] = Field(default=UNSET, alias="capacityLimits")
    generation: Optional[str] = UNSET
    """The generation of Amazon OpenSearch Serverless for the collection group. Valid values are CLASSIC and NEXTGEN."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class CreateCollectionGroupRequestDict(TypedDict):
    name: str
    standby_replicas: str
    description: NotRequired[str]
    tags: NotRequired[list[AossTagDict]]
    capacity_limits: NotRequired[CollectionGroupCapacityLimitsDict]
    generation: NotRequired[str]
    client_token: NotRequired[str]
