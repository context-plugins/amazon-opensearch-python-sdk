from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLifecyclePolicyRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of lifecycle policy."""

    name: str
    """The name of the lifecycle policy."""

    description: Optional[str] = UNSET
    """A description of the lifecycle policy."""

    policy: str
    """The JSON policy document to use as the content for the lifecycle policy."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""


class CreateLifecyclePolicyRequestDict(TypedDict):
    type_: str
    name: str
    description: NotRequired[str]
    policy: str
    client_token: NotRequired[str]
