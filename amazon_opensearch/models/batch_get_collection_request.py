from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchGetCollectionRequest(SdkBaseModel):
    ids: Optional[list[str]] = UNSET
    """A list of collection IDs. You can't provide names and IDs in the same request. The ID is part of the collection
    endpoint. You can also retrieve it using the ListCollections API."""

    names: Optional[list[str]] = UNSET
    """A list of collection names. You can't provide names and IDs in the same request."""


class BatchGetCollectionRequestDict(TypedDict):
    ids: NotRequired[list[str]]
    names: NotRequired[list[str]]
