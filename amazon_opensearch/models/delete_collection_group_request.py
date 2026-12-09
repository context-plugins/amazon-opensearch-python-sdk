from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCollectionGroupRequest(SdkBaseModel):
    id: str
    """The unique identifier of the collection group to delete."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class DeleteCollectionGroupRequestDict(TypedDict):
    id: str
    client_token: NotRequired[str]
