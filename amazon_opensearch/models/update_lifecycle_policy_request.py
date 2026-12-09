from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateLifecyclePolicyRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of lifecycle policy."""

    name: str
    """The name of the policy."""

    policy_version: str = Field(alias="policyVersion")
    """The version of the policy being updated."""

    description: Optional[str] = UNSET
    """A description of the lifecycle policy."""

    policy: Optional[str] = UNSET
    """The JSON policy document to use as the content for the lifecycle policy."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""


class UpdateLifecyclePolicyRequestDict(TypedDict):
    type_: str
    name: str
    policy_version: str
    description: NotRequired[str]
    policy: NotRequired[str]
    client_token: NotRequired[str]
