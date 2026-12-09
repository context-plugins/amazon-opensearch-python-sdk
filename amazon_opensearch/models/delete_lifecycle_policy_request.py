from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteLifecyclePolicyRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of lifecycle policy."""

    name: str
    """The name of the policy to delete."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class DeleteLifecyclePolicyRequestDict(TypedDict):
    type_: str
    name: str
    client_token: NotRequired[str]
