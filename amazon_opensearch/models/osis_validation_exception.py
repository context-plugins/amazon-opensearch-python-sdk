from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsisValidationException(SdkBaseModel):
    message: Optional[str] = UNSET


class OsisValidationExceptionDict(TypedDict):
    message: NotRequired[str]
