from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsisConflictException(SdkBaseModel):
    message: Optional[str] = UNSET


class OsisConflictExceptionDict(TypedDict):
    message: NotRequired[str]
