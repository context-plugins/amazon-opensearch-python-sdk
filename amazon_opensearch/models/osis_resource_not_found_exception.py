from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsisResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class OsisResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
