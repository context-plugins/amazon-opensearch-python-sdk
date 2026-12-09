from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.retention_action import RetentionActionOrStr


class RetentionOptions(SdkBaseModel):
    """Exactly one member is set."""

    retention_in_hours: Optional[int] = Field(default=UNSET, alias="RetentionInHours")
    """The number of hours to keep the cluster that you cut over from. The retention period starts when cutover
    completes. The minimum is 1 hour. In an UpdateClone response after cutover completes, this value is the number of
    hours remaining in the retention period, rounded up."""

    retention_action: Optional[RetentionActionOrStr] = Field(default=UNSET, alias="RetentionAction")
    """Ends the retention period now. Valid only after cutover completes."""


class RetentionOptionsDict(TypedDict):
    retention_in_hours: NotRequired[int]
    retention_action: NotRequired[RetentionActionOrStr]
