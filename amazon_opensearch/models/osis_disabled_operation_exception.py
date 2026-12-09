from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsisDisabledOperationException(SdkBaseModel):
    message: Optional[str] = UNSET


class OsisDisabledOperationExceptionDict(TypedDict):
    message: NotRequired[str]
