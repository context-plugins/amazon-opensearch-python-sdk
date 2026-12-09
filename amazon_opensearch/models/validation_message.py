from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationMessage(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The validation message."""


class ValidationMessageDict(TypedDict):
    message: NotRequired[str]
