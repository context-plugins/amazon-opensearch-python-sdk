from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceTypeElasticsearchClusterConfig(str, Enum):
    """The instance type for an Elasticsearch cluster. UltraWarm instance types are not supported for data instances."""

    M3_MEDIUM_ELASTICSEARCH = "m3.medium.elasticsearch"
    M3_LARGE_ELASTICSEARCH = "m3.large.elasticsearch"
    M3_XLARGE_ELASTICSEARCH = "m3.xlarge.elasticsearch"
    M3_2XLARGE_ELASTICSEARCH = "m3.2xlarge.elasticsearch"
    M4_LARGE_ELASTICSEARCH = "m4.large.elasticsearch"
    M4_XLARGE_ELASTICSEARCH = "m4.xlarge.elasticsearch"
    M4_2XLARGE_ELASTICSEARCH = "m4.2xlarge.elasticsearch"
    M4_4XLARGE_ELASTICSEARCH = "m4.4xlarge.elasticsearch"
    M4_10XLARGE_ELASTICSEARCH = "m4.10xlarge.elasticsearch"
    M5_LARGE_ELASTICSEARCH = "m5.large.elasticsearch"
    M5_XLARGE_ELASTICSEARCH = "m5.xlarge.elasticsearch"
    M5_2XLARGE_ELASTICSEARCH = "m5.2xlarge.elasticsearch"
    M5_4XLARGE_ELASTICSEARCH = "m5.4xlarge.elasticsearch"
    M5_12XLARGE_ELASTICSEARCH = "m5.12xlarge.elasticsearch"
    R5_LARGE_ELASTICSEARCH = "r5.large.elasticsearch"
    R5_XLARGE_ELASTICSEARCH = "r5.xlarge.elasticsearch"
    R5_2XLARGE_ELASTICSEARCH = "r5.2xlarge.elasticsearch"
    R5_4XLARGE_ELASTICSEARCH = "r5.4xlarge.elasticsearch"
    R5_12XLARGE_ELASTICSEARCH = "r5.12xlarge.elasticsearch"
    C5_LARGE_ELASTICSEARCH = "c5.large.elasticsearch"
    C5_XLARGE_ELASTICSEARCH = "c5.xlarge.elasticsearch"
    C5_2XLARGE_ELASTICSEARCH = "c5.2xlarge.elasticsearch"
    C5_4XLARGE_ELASTICSEARCH = "c5.4xlarge.elasticsearch"
    C5_9XLARGE_ELASTICSEARCH = "c5.9xlarge.elasticsearch"
    C5_18XLARGE_ELASTICSEARCH = "c5.18xlarge.elasticsearch"
    ULTRAWARM1_MEDIUM_ELASTICSEARCH = "ultrawarm1.medium.elasticsearch"
    ULTRAWARM1_LARGE_ELASTICSEARCH = "ultrawarm1.large.elasticsearch"
    T2_MICRO_ELASTICSEARCH = "t2.micro.elasticsearch"
    T2_SMALL_ELASTICSEARCH = "t2.small.elasticsearch"
    T2_MEDIUM_ELASTICSEARCH = "t2.medium.elasticsearch"
    R3_LARGE_ELASTICSEARCH = "r3.large.elasticsearch"
    R3_XLARGE_ELASTICSEARCH = "r3.xlarge.elasticsearch"
    R3_2XLARGE_ELASTICSEARCH = "r3.2xlarge.elasticsearch"
    R3_4XLARGE_ELASTICSEARCH = "r3.4xlarge.elasticsearch"
    R3_8XLARGE_ELASTICSEARCH = "r3.8xlarge.elasticsearch"
    I2_XLARGE_ELASTICSEARCH = "i2.xlarge.elasticsearch"
    I2_2XLARGE_ELASTICSEARCH = "i2.2xlarge.elasticsearch"
    D2_XLARGE_ELASTICSEARCH = "d2.xlarge.elasticsearch"
    D2_2XLARGE_ELASTICSEARCH = "d2.2xlarge.elasticsearch"
    D2_4XLARGE_ELASTICSEARCH = "d2.4xlarge.elasticsearch"
    D2_8XLARGE_ELASTICSEARCH = "d2.8xlarge.elasticsearch"
    C4_LARGE_ELASTICSEARCH = "c4.large.elasticsearch"
    C4_XLARGE_ELASTICSEARCH = "c4.xlarge.elasticsearch"
    C4_2XLARGE_ELASTICSEARCH = "c4.2xlarge.elasticsearch"
    C4_4XLARGE_ELASTICSEARCH = "c4.4xlarge.elasticsearch"
    C4_8XLARGE_ELASTICSEARCH = "c4.8xlarge.elasticsearch"
    R4_LARGE_ELASTICSEARCH = "r4.large.elasticsearch"
    R4_XLARGE_ELASTICSEARCH = "r4.xlarge.elasticsearch"
    R4_2XLARGE_ELASTICSEARCH = "r4.2xlarge.elasticsearch"
    R4_4XLARGE_ELASTICSEARCH = "r4.4xlarge.elasticsearch"
    R4_8XLARGE_ELASTICSEARCH = "r4.8xlarge.elasticsearch"
    R4_16XLARGE_ELASTICSEARCH = "r4.16xlarge.elasticsearch"
    I3_LARGE_ELASTICSEARCH = "i3.large.elasticsearch"
    I3_XLARGE_ELASTICSEARCH = "i3.xlarge.elasticsearch"
    I3_2XLARGE_ELASTICSEARCH = "i3.2xlarge.elasticsearch"
    I3_4XLARGE_ELASTICSEARCH = "i3.4xlarge.elasticsearch"
    I3_8XLARGE_ELASTICSEARCH = "i3.8xlarge.elasticsearch"
    I3_16XLARGE_ELASTICSEARCH = "i3.16xlarge.elasticsearch"

    __str__ = str.__str__


InstanceTypeElasticsearchClusterConfigOrStr: TypeAlias = Annotated[
    InstanceTypeElasticsearchClusterConfig | str, open_enum_validator(InstanceTypeElasticsearchClusterConfig)
]
