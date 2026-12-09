from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StorageTypeLimit(SdkBaseModel):
    limit_name: Optional[str] = Field(default=UNSET, alias="LimitName")
    """Name of storage limits that are applicable for the given storage type. If StorageType is ebs, the following
    options are available: MinimumVolumeSize - Minimum volume size that is available for the given storage type. Can be
    empty if not applicable. MaximumVolumeSize - Maximum volume size that is available for the given storage type. Can
    be empty if not applicable. MaximumIops - Maximum amount of IOPS that is available for the given the storage type.
    Can be empty if not applicable. MinimumIops - Minimum amount of IOPS that is available for the given the storage
    type. Can be empty if not applica"""

    limit_values: Optional[list[str]] = Field(default=UNSET, alias="LimitValues")
    """The limit values."""


class StorageTypeLimitDict(TypedDict):
    limit_name: NotRequired[str]
    limit_values: NotRequired[list[str]]
