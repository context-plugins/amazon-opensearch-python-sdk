from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AossResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class AossResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
