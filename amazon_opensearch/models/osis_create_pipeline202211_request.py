from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .buffer_options import BufferOptions, BufferOptionsDict
from .log_publishing_options import LogPublishingOptions, LogPublishingOptionsDict
from .osis_encryption_at_rest_options import OsisEncryptionAtRestOptions, OsisEncryptionAtRestOptionsDict
from .osis_tag import OsisTag, OsisTagDict
from .vpc_options_amazon_open_search_service_osis_api import (
    VpcOptionsAmazonOpenSearchServiceOsisApi,
    VpcOptionsAmazonOpenSearchServiceOsisApiDict,
)


class OsisCreatePipeline202211Request(SdkBaseModel):
    pipeline_name: str = Field(alias="PipelineName")
    """The name of the OpenSearch Ingestion pipeline to create. Pipeline names are unique across the pipelines owned by
    an account within an Amazon Web Services Region."""

    min_units: int = Field(alias="MinUnits")
    """The minimum pipeline capacity, in Ingestion Compute Units (ICUs)."""

    max_units: int = Field(alias="MaxUnits")
    """The maximum pipeline capacity, in Ingestion Compute Units (ICUs)."""

    pipeline_configuration_body: str = Field(alias="PipelineConfigurationBody")
    r"""The pipeline configuration in YAML format. The command accepts the pipeline configuration as a string or within
    a .yaml file. If you provide the configuration as a string, each new line must be escaped with \n."""

    log_publishing_options: Optional[LogPublishingOptions] = Field(default=UNSET, alias="LogPublishingOptions")
    vpc_options: Optional[VpcOptionsAmazonOpenSearchServiceOsisApi] = Field(default=UNSET, alias="VpcOptions")
    buffer_options: Optional[BufferOptions] = Field(default=UNSET, alias="BufferOptions")
    encryption_at_rest_options: Optional[OsisEncryptionAtRestOptions] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    tags: Optional[list[OsisTag]] = Field(default=UNSET, alias="Tags")
    """List of tags to add to the pipeline upon creation."""

    pipeline_role_arn: Optional[str] = Field(default=UNSET, alias="PipelineRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that grants the pipeline permission to access Amazon Web Services
    resources."""


class OsisCreatePipeline202211RequestDict(TypedDict):
    pipeline_name: str
    min_units: int
    max_units: int
    pipeline_configuration_body: str
    log_publishing_options: NotRequired[LogPublishingOptionsDict]
    vpc_options: NotRequired[VpcOptionsAmazonOpenSearchServiceOsisApiDict]
    buffer_options: NotRequired[BufferOptionsDict]
    encryption_at_rest_options: NotRequired[OsisEncryptionAtRestOptionsDict]
    tags: NotRequired[list[OsisTagDict]]
    pipeline_role_arn: NotRequired[str]
