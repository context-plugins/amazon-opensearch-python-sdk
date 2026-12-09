from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit import UnitOrStr


class Duration(SdkBaseModel):
    value: Optional[int] = Field(default=UNSET, alias="Value")
    """Integer to specify the value of a maintenance schedule duration."""

    unit: Optional[UnitOrStr] = Field(default=UNSET, alias="Unit")
    """The unit of measurement for the duration of a maintenance schedule."""


class DurationDict(TypedDict):
    value: NotRequired[int]
    unit: NotRequired[UnitOrStr]
