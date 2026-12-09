from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateSecurityPolicyRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of access policy."""

    name: str
    """The name of the policy."""

    policy_version: str = Field(alias="policyVersion")
    """The version of the policy being updated."""

    description: Optional[str] = UNSET
    """A description of the policy. Typically used to store information about the permissions defined in the policy."""

    policy: Optional[str] = UNSET
    """The JSON policy document to use as the content for the new policy."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class UpdateSecurityPolicyRequestDict(TypedDict):
    type_: str
    name: str
    policy_version: str
    description: NotRequired[str]
    policy: NotRequired[str]
    client_token: NotRequired[str]
