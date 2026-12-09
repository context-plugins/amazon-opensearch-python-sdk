from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityConfigSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the security configuration."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of security configuration."""

    config_version: Optional[str] = Field(default=UNSET, alias="configVersion")
    """The version of the security configuration."""

    description: Optional[str] = UNSET
    """The description of the security configuration."""

    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The Epoch time when the security configuration was created."""

    last_modified_date: Optional[int] = Field(default=UNSET, alias="lastModifiedDate")
    """The timestamp of when the configuration was last modified."""


class SecurityConfigSummaryDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    config_version: NotRequired[str]
    description: NotRequired[str]
    created_date: NotRequired[int]
    last_modified_date: NotRequired[int]
