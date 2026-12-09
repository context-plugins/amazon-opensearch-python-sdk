from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type_es_ebs_options import VolumeTypeEsEbsOptionsOrStr


class EsEbsOptions(SdkBaseModel):
    ebs_enabled: Optional[bool] = Field(default=UNSET, alias="EBSEnabled")
    """Specifies whether EBS-based storage is enabled."""

    volume_type: Optional[VolumeTypeEsEbsOptionsOrStr] = Field(default=UNSET, alias="VolumeType")
    """Specifies the volume type for EBS-based storage."""

    volume_size: Optional[int] = Field(default=UNSET, alias="VolumeSize")
    """Integer to specify the size of an EBS volume."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """Specifies the IOPS for Provisioned IOPS And GP3 EBS volume (SSD)."""

    throughput: Optional[int] = Field(default=UNSET, alias="Throughput")
    """Specifies the Throughput for GP3 EBS volume (SSD)."""


class EsEbsOptionsDict(TypedDict):
    ebs_enabled: NotRequired[bool]
    volume_type: NotRequired[VolumeTypeEsEbsOptionsOrStr]
    volume_size: NotRequired[int]
    iops: NotRequired[int]
    throughput: NotRequired[int]
