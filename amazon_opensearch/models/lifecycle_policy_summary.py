from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifecyclePolicySummary(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of lifecycle policy."""

    name: Optional[str] = UNSET
    """The name of the lifecycle policy."""

    policy_version: Optional[str] = Field(default=UNSET, alias="policyVersion")
    """The version of the lifecycle policy."""

    description: Optional[str] = UNSET
    """The description of the lifecycle policy."""

    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The Epoch time when the lifecycle policy was created."""

    last_modified_date: Optional[int] = Field(default=UNSET, alias="lastModifiedDate")
    """The date and time when the lifecycle policy was last modified."""


class LifecyclePolicySummaryDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    policy_version: NotRequired[str]
    description: NotRequired[str]
    created_date: NotRequired[int]
    last_modified_date: NotRequired[int]
