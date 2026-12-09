from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .buffer_options import BufferOptions, BufferOptionsDict
from .log_publishing_options import LogPublishingOptions, LogPublishingOptionsDict
from .osis_encryption_at_rest_options import OsisEncryptionAtRestOptions, OsisEncryptionAtRestOptionsDict


class OsisUpdatePipeline202211Request(SdkBaseModel):
    min_units: Optional[int] = Field(default=UNSET, alias="MinUnits")
    """The minimum pipeline capacity, in Ingestion Compute Units (ICUs)."""

    max_units: Optional[int] = Field(default=UNSET, alias="MaxUnits")
    """The maximum pipeline capacity, in Ingestion Compute Units (ICUs)"""

    pipeline_configuration_body: Optional[str] = Field(default=UNSET, alias="PipelineConfigurationBody")
    r"""The pipeline configuration in YAML format. The command accepts the pipeline configuration as a string or within
    a .yaml file. If you provide the configuration as a string, each new line must be escaped with \n."""

    log_publishing_options: Optional[LogPublishingOptions] = Field(default=UNSET, alias="LogPublishingOptions")
    buffer_options: Optional[BufferOptions] = Field(default=UNSET, alias="BufferOptions")
    encryption_at_rest_options: Optional[OsisEncryptionAtRestOptions] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    pipeline_role_arn: Optional[str] = Field(default=UNSET, alias="PipelineRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that grants the pipeline permission to access Amazon Web Services
    resources."""


class OsisUpdatePipeline202211RequestDict(TypedDict):
    min_units: NotRequired[int]
    max_units: NotRequired[int]
    pipeline_configuration_body: NotRequired[str]
    log_publishing_options: NotRequired[LogPublishingOptionsDict]
    buffer_options: NotRequired[BufferOptionsDict]
    encryption_at_rest_options: NotRequired[OsisEncryptionAtRestOptionsDict]
    pipeline_role_arn: NotRequired[str]
