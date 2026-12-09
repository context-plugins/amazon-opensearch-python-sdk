from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCollectionDetail(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the collection."""

    name: Optional[str] = UNSET
    """The name of the collection."""

    status: Optional[str] = UNSET
    """The current status of the collection."""

    deletion_protection: Optional[str] = Field(default=UNSET, alias="deletionProtection")
    """Indicates whether deletion protection is ENABLED or DISABLED for the collection."""


class DeleteCollectionDetailDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    deletion_protection: NotRequired[str]
