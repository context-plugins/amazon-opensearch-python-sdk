from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CollectionGroupCapacityLimits(SdkBaseModel):
    max_indexing_capacity_in_ocu: Optional[float] = Field(default=UNSET, alias="maxIndexingCapacityInOCU")
    """The maximum indexing capacity for collections in the group."""

    max_search_capacity_in_ocu: Optional[float] = Field(default=UNSET, alias="maxSearchCapacityInOCU")
    """The maximum search capacity for collections in the group."""

    min_indexing_capacity_in_ocu: Optional[float] = Field(default=UNSET, alias="minIndexingCapacityInOCU")
    """The minimum indexing capacity for collections in the group."""

    min_search_capacity_in_ocu: Optional[float] = Field(default=UNSET, alias="minSearchCapacityInOCU")
    """The minimum search capacity for collections in the group."""


class CollectionGroupCapacityLimitsDict(TypedDict):
    max_indexing_capacity_in_ocu: NotRequired[float]
    max_search_capacity_in_ocu: NotRequired[float]
    min_indexing_capacity_in_ocu: NotRequired[float]
    min_search_capacity_in_ocu: NotRequired[float]
