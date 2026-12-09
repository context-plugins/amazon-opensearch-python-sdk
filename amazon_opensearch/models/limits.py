from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_limit import AdditionalLimit, AdditionalLimitDict
from .instance_limits import InstanceLimits, InstanceLimitsDict
from .storage_type import StorageType, StorageTypeDict


class Limits(SdkBaseModel):
    storage_types: Optional[list[StorageType]] = Field(default=UNSET, alias="StorageTypes")
    """Storage-related attributes that are available for a given instance type."""

    instance_limits: Optional[InstanceLimits] = Field(default=UNSET, alias="InstanceLimits")
    additional_limits: Optional[list[AdditionalLimit]] = Field(default=UNSET, alias="AdditionalLimits")
    """List of additional limits that are specific to a given instance type for each of its instance roles."""


class LimitsDict(TypedDict):
    storage_types: NotRequired[list[StorageTypeDict]]
    instance_limits: NotRequired[InstanceLimitsDict]
    additional_limits: NotRequired[list[AdditionalLimitDict]]
