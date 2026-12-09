from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessPolicySummary(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of access policy. Currently, the only available type is data."""

    name: Optional[str] = UNSET
    """The name of the access policy."""

    policy_version: Optional[str] = Field(default=UNSET, alias="policyVersion")
    """The version of the policy."""

    description: Optional[str] = UNSET
    """The description of the access policy."""

    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The Epoch time when the access policy was created."""

    last_modified_date: Optional[int] = Field(default=UNSET, alias="lastModifiedDate")
    """The date and time when the collection was last modified."""


class AccessPolicySummaryDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    policy_version: NotRequired[str]
    description: NotRequired[str]
    created_date: NotRequired[int]
    last_modified_date: NotRequired[int]
