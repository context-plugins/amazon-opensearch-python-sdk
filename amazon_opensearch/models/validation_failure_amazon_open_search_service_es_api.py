from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.severity_validation_failure import SeverityValidationFailureOrStr


class ValidationFailureAmazonOpenSearchServiceEsApi(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The error code of the failure."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message corresponding to the failure."""

    severity: Optional[SeverityValidationFailureOrStr] = Field(default=UNSET, alias="Severity")
    """The severity of the validation failure."""


class ValidationFailureAmazonOpenSearchServiceEsApiDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    severity: NotRequired[SeverityValidationFailureOrStr]
