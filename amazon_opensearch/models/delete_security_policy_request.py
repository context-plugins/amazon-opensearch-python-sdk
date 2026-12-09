from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteSecurityPolicyRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of policy."""

    name: str
    """The name of the policy to delete."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class DeleteSecurityPolicyRequestDict(TypedDict):
    type_: str
    name: str
    client_token: NotRequired[str]
