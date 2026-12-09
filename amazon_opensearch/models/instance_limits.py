from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_count_limits import InstanceCountLimits, InstanceCountLimitsDict


class InstanceLimits(SdkBaseModel):
    instance_count_limits: Optional[InstanceCountLimits] = Field(default=UNSET, alias="InstanceCountLimits")


class InstanceLimitsDict(TypedDict):
    instance_count_limits: NotRequired[InstanceCountLimitsDict]
