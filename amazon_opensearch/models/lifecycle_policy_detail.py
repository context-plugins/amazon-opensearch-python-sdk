from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifecyclePolicyDetail(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of lifecycle policy."""

    name: Optional[str] = UNSET
    """The name of the lifecycle policy."""

    policy_version: Optional[str] = Field(default=UNSET, alias="policyVersion")
    """The version of the lifecycle policy."""

    description: Optional[str] = UNSET
    """The description of the lifecycle policy."""

    policy: Optional[dict[str, Any]] = UNSET
    """The JSON policy document without any whitespaces."""

    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The date the lifecycle policy was created."""

    last_modified_date: Optional[int] = Field(default=UNSET, alias="lastModifiedDate")
    """The timestamp of when the lifecycle policy was last modified."""


class LifecyclePolicyDetailDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    policy_version: NotRequired[str]
    description: NotRequired[str]
    policy: NotRequired[dict[str, Any]]
    created_date: NotRequired[int]
    last_modified_date: NotRequired[int]
