from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsisAccessDeniedException(SdkBaseModel):
    message: Optional[str] = UNSET


class OsisAccessDeniedExceptionDict(TypedDict):
    message: NotRequired[str]
