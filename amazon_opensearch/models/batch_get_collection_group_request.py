from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchGetCollectionGroupRequest(SdkBaseModel):
    ids: Optional[list[str]] = UNSET
    """A list of collection group IDs. You can't provide names and IDs in the same request."""

    names: Optional[list[str]] = UNSET
    """A list of collection group names. You can't provide names and IDs in the same request."""


class BatchGetCollectionGroupRequestDict(TypedDict):
    ids: NotRequired[list[str]]
    names: NotRequired[list[str]]
