from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSecurityPolicyRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of security policy."""

    name: str
    """The name of the policy."""

    description: Optional[str] = UNSET
    """A description of the policy. Typically used to store information about the permissions defined in the policy."""

    policy: str
    """The JSON policy document to use as the content for the new policy."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class CreateSecurityPolicyRequestDict(TypedDict):
    type_: str
    name: str
    description: NotRequired[str]
    policy: str
    client_token: NotRequired[str]
