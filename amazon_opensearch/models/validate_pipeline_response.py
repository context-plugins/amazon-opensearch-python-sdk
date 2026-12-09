from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_message import ValidationMessage, ValidationMessageDict


class ValidatePipelineResponse(SdkBaseModel):
    is_valid: Optional[bool] = Field(default=UNSET, alias="isValid")
    """A boolean indicating whether or not the pipeline configuration is valid."""

    errors: Optional[list[ValidationMessage]] = Field(default=UNSET, alias="Errors")
    """A list of errors if the configuration is invalid."""


class ValidatePipelineResponseDict(TypedDict):
    is_valid: NotRequired[bool]
    errors: NotRequired[list[ValidationMessageDict]]
