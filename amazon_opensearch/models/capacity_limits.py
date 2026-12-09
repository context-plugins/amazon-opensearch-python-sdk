from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityLimits(SdkBaseModel):
    max_indexing_capacity_in_ocu: Optional[int] = Field(default=UNSET, alias="maxIndexingCapacityInOCU")
    """The maximum indexing capacity for collections."""

    max_search_capacity_in_ocu: Optional[int] = Field(default=UNSET, alias="maxSearchCapacityInOCU")
    """The maximum search capacity for collections."""


class CapacityLimitsDict(TypedDict):
    max_indexing_capacity_in_ocu: NotRequired[int]
    max_search_capacity_in_ocu: NotRequired[int]
