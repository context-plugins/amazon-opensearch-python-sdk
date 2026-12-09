from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type_ebs_options import VolumeTypeEbsOptionsOrStr


class EbsOptionsAmazonOpenSearchServiceEsApi(SdkBaseModel):
    ebs_enabled: Optional[bool] = Field(default=UNSET, alias="EBSEnabled")
    """Indicates whether EBS volumes are attached to data nodes in an OpenSearch Service domain."""

    volume_type: Optional[VolumeTypeEbsOptionsOrStr] = Field(default=UNSET, alias="VolumeType")
    """Specifies the type of EBS volumes attached to data nodes."""

    volume_size: Optional[int] = Field(default=UNSET, alias="VolumeSize")
    """Specifies the size (in GiB) of EBS volumes attached to data nodes."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """Specifies the baseline input/output (I/O) performance of EBS volumes attached to data nodes. Applicable only for
    the gp3 and provisioned IOPS EBS volume types."""

    throughput: Optional[int] = Field(default=UNSET, alias="Throughput")
    """Specifies the throughput (in MiB/s) of the EBS volumes attached to data nodes. Applicable only for the gp3 volume
    type."""


class EbsOptionsAmazonOpenSearchServiceEsApiDict(TypedDict):
    ebs_enabled: NotRequired[bool]
    volume_type: NotRequired[VolumeTypeEbsOptionsOrStr]
    volume_size: NotRequired[int]
    iops: NotRequired[int]
    throughput: NotRequired[int]
