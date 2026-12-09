from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IngestionFailureReason(SdkBaseModel):
    code: Optional[str] = UNSET
    """The code that identifies the reason for the failure."""

    message: Optional[str] = UNSET
    """A description of the reason for the failure."""


class IngestionFailureReasonDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
