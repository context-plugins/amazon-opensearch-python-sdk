from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsisInternalException(SdkBaseModel):
    message: Optional[str] = UNSET


class OsisInternalExceptionDict(TypedDict):
    message: NotRequired[str]
