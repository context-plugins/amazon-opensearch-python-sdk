from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AossResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class AossResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
