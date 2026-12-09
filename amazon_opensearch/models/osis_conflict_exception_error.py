from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsisConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class OsisConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
