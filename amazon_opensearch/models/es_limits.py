from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_additional_limit import EsAdditionalLimit, EsAdditionalLimitDict
from .es_storage_type import EsStorageType, EsStorageTypeDict
from .instance_limits import InstanceLimits, InstanceLimitsDict


class EsLimits(SdkBaseModel):
    storage_types: Optional[list[EsStorageType]] = Field(default=UNSET, alias="StorageTypes")
    """StorageType represents the list of storage related types and attributes that are available for given
    InstanceType."""

    instance_limits: Optional[InstanceLimits] = Field(default=UNSET, alias="InstanceLimits")
    additional_limits: Optional[list[EsAdditionalLimit]] = Field(default=UNSET, alias="AdditionalLimits")
    """List of additional limits that are specific to a given InstanceType and for each of it's InstanceRole ."""


class EsLimitsDict(TypedDict):
    storage_types: NotRequired[list[EsStorageTypeDict]]
    instance_limits: NotRequired[InstanceLimitsDict]
    additional_limits: NotRequired[list[EsAdditionalLimitDict]]
