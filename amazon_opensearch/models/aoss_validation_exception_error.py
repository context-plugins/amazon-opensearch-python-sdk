from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AossValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class AossValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
