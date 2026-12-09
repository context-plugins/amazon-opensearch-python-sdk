from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsisInvalidPaginationTokenException(SdkBaseModel):
    message: Optional[str] = UNSET


class OsisInvalidPaginationTokenExceptionDict(TypedDict):
    message: NotRequired[str]
