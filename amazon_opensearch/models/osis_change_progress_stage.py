from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_osis_change_progress_stage import StatusOsisChangeProgressStageOrStr


class OsisChangeProgressStage(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the stage."""

    status: Optional[StatusOsisChangeProgressStageOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the stage that the change is in."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the stage."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The most recent updated timestamp of the stage."""


class OsisChangeProgressStageDict(TypedDict):
    name: NotRequired[str]
    status: NotRequired[StatusOsisChangeProgressStageOrStr]
    description: NotRequired[str]
    last_updated_at: NotRequired[RFC3339DateTime]
