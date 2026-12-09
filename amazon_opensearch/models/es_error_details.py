from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsErrorDetails(SdkBaseModel):
    error_type: Optional[str] = Field(default=UNSET, alias="ErrorType")
    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")


class EsErrorDetailsDict(TypedDict):
    error_type: NotRequired[str]
    error_message: NotRequired[str]
