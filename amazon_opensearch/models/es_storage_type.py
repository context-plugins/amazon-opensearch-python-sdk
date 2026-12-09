from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_storage_type_limit import EsStorageTypeLimit, EsStorageTypeLimitDict


class EsStorageType(SdkBaseModel):
    storage_type_name: Optional[str] = Field(default=UNSET, alias="StorageTypeName")
    storage_sub_type_name: Optional[str] = Field(default=UNSET, alias="StorageSubTypeName")
    storage_type_limits: Optional[list[EsStorageTypeLimit]] = Field(default=UNSET, alias="StorageTypeLimits")
    """List of limits that are applicable for given storage type."""


class EsStorageTypeDict(TypedDict):
    storage_type_name: NotRequired[str]
    storage_sub_type_name: NotRequired[str]
    storage_type_limits: NotRequired[list[EsStorageTypeLimitDict]]
