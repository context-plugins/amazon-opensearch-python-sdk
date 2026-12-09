from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fips_endpoints import FipsEndpoints, FipsEndpointsDict
from .vector_options import VectorOptions, VectorOptionsDict


class CollectionDetail(SdkBaseModel):
    id: Optional[str] = UNSET
    """A unique identifier for the collection."""

    name: Optional[str] = UNSET
    """The name of the collection."""

    status: Optional[str] = UNSET
    """The current status of the collection."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of collection."""

    description: Optional[str] = UNSET
    """A description of the collection."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the collection."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the Amazon Web Services KMS key used to encrypt the collection."""

    standby_replicas: Optional[str] = Field(default=UNSET, alias="standbyReplicas")
    """Details about an OpenSearch Serverless collection."""

    deletion_protection: Optional[str] = Field(default=UNSET, alias="deletionProtection")
    """Indicates whether deletion protection is ENABLED or DISABLED for the collection."""

    vector_options: Optional[VectorOptions] = Field(default=UNSET, alias="vectorOptions")
    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The Epoch time when the collection was created."""

    last_modified_date: Optional[int] = Field(default=UNSET, alias="lastModifiedDate")
    """The date and time when the collection was last modified."""

    collection_endpoint: Optional[str] = Field(default=UNSET, alias="collectionEndpoint")
    """Collection-specific endpoint used to submit index, search, and data upload requests to an OpenSearch Serverless
    collection."""

    dashboard_endpoint: Optional[str] = Field(default=UNSET, alias="dashboardEndpoint")
    """Collection-specific endpoint used to access OpenSearch Dashboards."""

    fips_endpoints: Optional[FipsEndpoints] = Field(default=UNSET, alias="fipsEndpoints")
    failure_code: Optional[str] = Field(default=UNSET, alias="failureCode")
    """A failure code associated with the request."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """A message associated with the failure code."""

    collection_group_name: Optional[str] = Field(default=UNSET, alias="collectionGroupName")
    """The name of the collection group that contains this collection."""


class CollectionDetailDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    type_: NotRequired[str]
    description: NotRequired[str]
    arn: NotRequired[str]
    kms_key_arn: NotRequired[str]
    standby_replicas: NotRequired[str]
    deletion_protection: NotRequired[str]
    vector_options: NotRequired[VectorOptionsDict]
    created_date: NotRequired[int]
    last_modified_date: NotRequired[int]
    collection_endpoint: NotRequired[str]
    dashboard_endpoint: NotRequired[str]
    fips_endpoints: NotRequired[FipsEndpointsDict]
    failure_code: NotRequired[str]
    failure_message: NotRequired[str]
    collection_group_name: NotRequired[str]
