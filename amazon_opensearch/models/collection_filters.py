from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CollectionFilters(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the collection."""

    status: Optional[str] = UNSET
    """The current status of the collection."""

    collection_group_name: Optional[str] = Field(default=UNSET, alias="collectionGroupName")
    """The name of the collection group to filter by."""


class CollectionFiltersDict(TypedDict):
    name: NotRequired[str]
    status: NotRequired[str]
    collection_group_name: NotRequired[str]
