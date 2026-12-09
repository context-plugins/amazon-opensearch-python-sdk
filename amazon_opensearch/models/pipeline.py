from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .buffer_options import BufferOptions, BufferOptionsDict
from .enums.status_creating_updating import StatusCreatingUpdatingOrStr
from .log_publishing_options import LogPublishingOptions, LogPublishingOptionsDict
from .osis_encryption_at_rest_options import OsisEncryptionAtRestOptions, OsisEncryptionAtRestOptionsDict
from .osis_tag import OsisTag, OsisTagDict
from .osis_vpc_endpoint import OsisVpcEndpoint, OsisVpcEndpointDict
from .pipeline_destination import PipelineDestination, PipelineDestinationDict
from .pipeline_status_reason import PipelineStatusReason, PipelineStatusReasonDict
from .service_vpc_endpoint import ServiceVpcEndpoint, ServiceVpcEndpointDict


class Pipeline(SdkBaseModel):
    pipeline_name: Optional[str] = Field(default=UNSET, alias="PipelineName")
    """The name of the pipeline."""

    pipeline_arn: Optional[str] = Field(default=UNSET, alias="PipelineArn")
    """The Amazon Resource Name (ARN) of the pipeline."""

    min_units: Optional[int] = Field(default=UNSET, alias="MinUnits")
    """The minimum pipeline capacity, in Ingestion Compute Units (ICUs)."""

    max_units: Optional[int] = Field(default=UNSET, alias="MaxUnits")
    """The maximum pipeline capacity, in Ingestion Compute Units (ICUs)."""

    status: Optional[StatusCreatingUpdatingOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the pipeline."""

    status_reason: Optional[PipelineStatusReason] = Field(default=UNSET, alias="StatusReason")
    pipeline_configuration_body: Optional[str] = Field(default=UNSET, alias="PipelineConfigurationBody")
    """The Data Prepper pipeline configuration in YAML format."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time when the pipeline was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The date and time when the pipeline was last updated."""

    ingest_endpoint_urls: Optional[list[str]] = Field(default=UNSET, alias="IngestEndpointUrls")
    """The ingestion endpoints for the pipeline, which you can send data to."""

    log_publishing_options: Optional[LogPublishingOptions] = Field(default=UNSET, alias="LogPublishingOptions")
    vpc_endpoints: Optional[list[OsisVpcEndpoint]] = Field(default=UNSET, alias="VpcEndpoints")
    """The VPC interface endpoints that have access to the pipeline."""

    buffer_options: Optional[BufferOptions] = Field(default=UNSET, alias="BufferOptions")
    encryption_at_rest_options: Optional[OsisEncryptionAtRestOptions] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    vpc_endpoint_service: Optional[str] = Field(default=UNSET, alias="VpcEndpointService")
    """The VPC endpoint service name for the pipeline."""

    service_vpc_endpoints: Optional[list[ServiceVpcEndpoint]] = Field(default=UNSET, alias="ServiceVpcEndpoints")
    """A list of VPC endpoints that OpenSearch Ingestion has created to other Amazon Web Services services."""

    destinations: Optional[list[PipelineDestination]] = Field(default=UNSET, alias="Destinations")
    """Destinations to which the pipeline writes data."""

    tags: Optional[list[OsisTag]] = Field(default=UNSET, alias="Tags")
    """A list of tags associated with the given pipeline."""

    pipeline_role_arn: Optional[str] = Field(default=UNSET, alias="PipelineRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that the pipeline uses to access AWS resources."""


class PipelineDict(TypedDict):
    pipeline_name: NotRequired[str]
    pipeline_arn: NotRequired[str]
    min_units: NotRequired[int]
    max_units: NotRequired[int]
    status: NotRequired[StatusCreatingUpdatingOrStr]
    status_reason: NotRequired[PipelineStatusReasonDict]
    pipeline_configuration_body: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    ingest_endpoint_urls: NotRequired[list[str]]
    log_publishing_options: NotRequired[LogPublishingOptionsDict]
    vpc_endpoints: NotRequired[list[OsisVpcEndpointDict]]
    buffer_options: NotRequired[BufferOptionsDict]
    encryption_at_rest_options: NotRequired[OsisEncryptionAtRestOptionsDict]
    vpc_endpoint_service: NotRequired[str]
    service_vpc_endpoints: NotRequired[list[ServiceVpcEndpointDict]]
    destinations: NotRequired[list[PipelineDestinationDict]]
    tags: NotRequired[list[OsisTagDict]]
    pipeline_role_arn: NotRequired[str]
