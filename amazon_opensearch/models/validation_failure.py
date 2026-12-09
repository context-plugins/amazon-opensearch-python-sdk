from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.severity import SeverityOrStr


class ValidationFailure(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The error code of the failure."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message corresponding to the failure."""

    severity: Optional[SeverityOrStr] = Field(default=UNSET, alias="Severity")
    """The severity of the validation failure."""


class ValidationFailureDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    severity: NotRequired[SeverityOrStr]
