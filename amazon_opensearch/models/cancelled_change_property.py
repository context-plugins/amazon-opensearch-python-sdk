from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelledChangeProperty(SdkBaseModel):
    property_name: Optional[str] = Field(default=UNSET, alias="PropertyName")
    """The name of the property whose change was cancelled."""

    cancelled_value: Optional[str] = Field(default=UNSET, alias="CancelledValue")
    """The pending value of the property that was cancelled. This would have been the eventual value of the property if
    the chance had not been cancelled."""

    active_value: Optional[str] = Field(default=UNSET, alias="ActiveValue")
    """The current value of the property, after the change was cancelled."""


class CancelledChangePropertyDict(TypedDict):
    property_name: NotRequired[str]
    cancelled_value: NotRequired[str]
    active_value: NotRequired[str]
