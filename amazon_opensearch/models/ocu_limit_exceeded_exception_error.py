from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OcuLimitExceededExceptionError(SdkBaseModel):
    message: str
    """Description of the error."""


class OcuLimitExceededExceptionErrorDict(TypedDict):
    message: str
