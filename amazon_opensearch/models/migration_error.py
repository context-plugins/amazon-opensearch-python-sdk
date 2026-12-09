from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MigrationError(SdkBaseModel):
    code: Optional[str] = UNSET
    """The error code identifying the type of failure."""

    message: Optional[str] = UNSET
    """A human-readable description of the error."""


class MigrationErrorDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
