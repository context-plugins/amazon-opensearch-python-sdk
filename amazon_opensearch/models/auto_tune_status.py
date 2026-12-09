from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_auto_tune_status import StateAutoTuneStatusOrStr


class AutoTuneStatus(SdkBaseModel):
    creation_date: RFC3339DateTime = Field(alias="CreationDate")
    """Date and time when Auto-Tune was enabled for the domain."""

    update_date: RFC3339DateTime = Field(alias="UpdateDate")
    """Date and time when the Auto-Tune options were last updated for the domain."""

    update_version: Optional[int] = Field(default=UNSET, alias="UpdateVersion")
    """The latest version of the Auto-Tune options."""

    state: StateAutoTuneStatusOrStr = Field(alias="State")
    """The current state of Auto-Tune on the domain."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """Any errors that occurred while enabling or disabling Auto-Tune."""

    pending_deletion: Optional[bool] = Field(default=UNSET, alias="PendingDeletion")
    """Indicates whether the domain is being deleted."""


class AutoTuneStatusDict(TypedDict):
    creation_date: RFC3339DateTime
    update_date: RFC3339DateTime
    update_version: NotRequired[int]
    state: StateAutoTuneStatusOrStr
    error_message: NotRequired[str]
    pending_deletion: NotRequired[bool]
