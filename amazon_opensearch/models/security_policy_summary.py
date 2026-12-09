from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityPolicySummary(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of security policy."""

    name: Optional[str] = UNSET
    """The name of the policy."""

    policy_version: Optional[str] = Field(default=UNSET, alias="policyVersion")
    """The version of the policy."""

    description: Optional[str] = UNSET
    """The description of the security policy."""

    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The date the policy was created."""

    last_modified_date: Optional[int] = Field(default=UNSET, alias="lastModifiedDate")
    """The timestamp of when the policy was last modified."""


class SecurityPolicySummaryDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    policy_version: NotRequired[str]
    description: NotRequired[str]
    created_date: NotRequired[int]
    last_modified_date: NotRequired[int]
