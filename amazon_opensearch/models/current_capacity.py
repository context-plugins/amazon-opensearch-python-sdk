from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_details import CapacityDetails, CapacityDetailsDict


class CurrentCapacity(SdkBaseModel):
    search: Optional[CapacityDetails] = UNSET
    indexing: Optional[CapacityDetails] = UNSET


class CurrentCapacityDict(TypedDict):
    search: NotRequired[CapacityDetailsDict]
    indexing: NotRequired[CapacityDetailsDict]
