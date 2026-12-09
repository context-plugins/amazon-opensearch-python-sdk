from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorDetails(SdkBaseModel):
    error_type: Optional[str] = Field(default=UNSET, alias="ErrorType")
    """The type of error that occurred."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """A message describing the error."""


class ErrorDetailsDict(TypedDict):
    error_type: NotRequired[str]
    error_message: NotRequired[str]
