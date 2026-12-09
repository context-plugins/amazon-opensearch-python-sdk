from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AossValidationException(SdkBaseModel):
    message: Optional[str] = UNSET


class AossValidationExceptionDict(TypedDict):
    message: NotRequired[str]
