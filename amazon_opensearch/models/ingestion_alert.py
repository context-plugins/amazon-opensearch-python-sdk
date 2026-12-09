from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IngestionAlert(SdkBaseModel):
    code: Optional[str] = UNSET
    """The code that identifies the alert."""

    message: Optional[str] = UNSET
    """A description of the alert."""


class IngestionAlertDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
