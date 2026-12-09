from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage_type_limit import StorageTypeLimit, StorageTypeLimitDict


class StorageType(SdkBaseModel):
    storage_type_name: Optional[str] = Field(default=UNSET, alias="StorageTypeName")
    """The name of the storage type."""

    storage_sub_type_name: Optional[str] = Field(default=UNSET, alias="StorageSubTypeName")
    """The storage sub-type, such as gp3 or io1."""

    storage_type_limits: Optional[list[StorageTypeLimit]] = Field(default=UNSET, alias="StorageTypeLimits")
    """Limits that are applicable for the given storage type."""


class StorageTypeDict(TypedDict):
    storage_type_name: NotRequired[str]
    storage_sub_type_name: NotRequired[str]
    storage_type_limits: NotRequired[list[StorageTypeLimitDict]]
