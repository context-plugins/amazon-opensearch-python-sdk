from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsStorageTypeLimit(SdkBaseModel):
    limit_name: Optional[str] = Field(default=UNSET, alias="LimitName")
    """Name of storage limits that are applicable for given storage type. If StorageType is ebs, following storage
    options are applicable MinimumVolumeSize Minimum amount of volume size that is applicable for given storage type.It
    can be empty if it is not applicable. MaximumVolumeSize Maximum amount of volume size that is applicable for given
    storage type.It can be empty if it is not applicable. MaximumIops Maximum amount of Iops that is applicable for
    given storage type.It can be empty if it is not applicable. MinimumIops Minimum amount of Iops that is applicable
    for given storage type.It can be em"""

    limit_values: Optional[list[str]] = Field(default=UNSET, alias="LimitValues")
    """Values for the StorageTypeLimit$LimitName ."""


class EsStorageTypeLimitDict(TypedDict):
    limit_name: NotRequired[str]
    limit_values: NotRequired[list[str]]
