from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_limits import CapacityLimits, CapacityLimitsDict


class AccountSettingsDetail(SdkBaseModel):
    capacity_limits: Optional[CapacityLimits] = Field(default=UNSET, alias="capacityLimits")


class AccountSettingsDetailDict(TypedDict):
    capacity_limits: NotRequired[CapacityLimitsDict]
