from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OcuLimitExceededException(SdkBaseModel):
    message: str
    """Description of the error."""


class OcuLimitExceededExceptionDict(TypedDict):
    message: str
