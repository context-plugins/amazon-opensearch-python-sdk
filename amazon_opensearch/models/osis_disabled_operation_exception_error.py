from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsisDisabledOperationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class OsisDisabledOperationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
