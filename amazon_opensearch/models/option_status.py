from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state import StateOrStr


class OptionStatus(SdkBaseModel):
    creation_date: RFC3339DateTime = Field(alias="CreationDate")
    """The timestamp when the entity was created."""

    update_date: RFC3339DateTime = Field(alias="UpdateDate")
    """The timestamp of the last time the entity was updated."""

    update_version: Optional[int] = Field(default=UNSET, alias="UpdateVersion")
    """The latest version of the entity."""

    state: StateOrStr = Field(alias="State")
    """The state of the entity."""

    pending_deletion: Optional[bool] = Field(default=UNSET, alias="PendingDeletion")
    """Indicates whether the entity is being deleted."""


class OptionStatusDict(TypedDict):
    creation_date: RFC3339DateTime
    update_date: RFC3339DateTime
    update_version: NotRequired[int]
    state: StateOrStr
    pending_deletion: NotRequired[bool]
