from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit_es_duration import UnitEsDurationOrStr


class EsDuration(SdkBaseModel):
    value: Optional[int] = Field(default=UNSET, alias="Value")
    """Integer to specify the value of a maintenance schedule duration. See the Developer Guide for more information."""

    unit: Optional[UnitEsDurationOrStr] = Field(default=UNSET, alias="Unit")
    """Specifies the unit of a maintenance schedule duration. Valid value is HOURS. See the Developer Guide for more
    information."""


class EsDurationDict(TypedDict):
    value: NotRequired[int]
    unit: NotRequired[UnitEsDurationOrStr]
