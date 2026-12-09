from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ChangeProgressStage(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the stage."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the stage."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the stage."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdated")
    """The most recent updated timestamp of the stage."""


class ChangeProgressStageDict(TypedDict):
    name: NotRequired[str]
    status: NotRequired[str]
    description: NotRequired[str]
    last_updated: NotRequired[RFC3339DateTime]
