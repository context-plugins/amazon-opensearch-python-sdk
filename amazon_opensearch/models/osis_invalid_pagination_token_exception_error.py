from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsisInvalidPaginationTokenExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class OsisInvalidPaginationTokenExceptionErrorDict(TypedDict):
    message: NotRequired[str]
