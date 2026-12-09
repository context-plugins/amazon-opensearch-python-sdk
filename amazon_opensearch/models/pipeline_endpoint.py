from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_creating_amazon_open_search_service_osis_api import StatusCreatingAmazonOpenSearchServiceOsisApiOrStr
from .pipeline_endpoint_vpc_options import PipelineEndpointVpcOptions, PipelineEndpointVpcOptionsDict


class PipelineEndpoint(SdkBaseModel):
    pipeline_arn: Optional[str] = Field(default=UNSET, alias="PipelineArn")
    """The Amazon Resource Name (ARN) of the pipeline associated with this endpoint."""

    endpoint_id: Optional[str] = Field(default=UNSET, alias="EndpointId")
    """The unique identifier for the pipeline endpoint."""

    status: Optional[StatusCreatingAmazonOpenSearchServiceOsisApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the pipeline endpoint."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC where the pipeline endpoint is created."""

    vpc_options: Optional[PipelineEndpointVpcOptions] = Field(default=UNSET, alias="VpcOptions")
    ingest_endpoint_url: Optional[str] = Field(default=UNSET, alias="IngestEndpointUrl")
    """The URL used to ingest data to the pipeline through the VPC endpoint."""


class PipelineEndpointDict(TypedDict):
    pipeline_arn: NotRequired[str]
    endpoint_id: NotRequired[str]
    status: NotRequired[StatusCreatingAmazonOpenSearchServiceOsisApiOrStr]
    vpc_id: NotRequired[str]
    vpc_options: NotRequired[PipelineEndpointVpcOptionsDict]
    ingest_endpoint_url: NotRequired[str]
