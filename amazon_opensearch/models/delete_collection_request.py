from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCollectionRequest(SdkBaseModel):
    id: str
    """The unique identifier of the collection. For example, 1iu5usc406kd. The ID is part of the collection endpoint.
    You can also retrieve it using the ListCollections API."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""


class DeleteCollectionRequestDict(TypedDict):
    id: str
    client_token: NotRequired[str]
