from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .direct_query_data_source_type import DirectQueryDataSourceType, DirectQueryDataSourceTypeDict


class GetDirectQueryDataSourceResponse(SdkBaseModel):
    data_source_name: Optional[str] = Field(default=UNSET, alias="DataSourceName")
    """A unique, user-defined label to identify the data source within your OpenSearch Service environment."""

    data_source_type: Optional[DirectQueryDataSourceType] = Field(default=UNSET, alias="DataSourceType")
    """Exactly one member is set."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description that provides additional context and details about the data source."""

    open_search_arns: Optional[list[str]] = Field(default=UNSET, alias="OpenSearchArns")
    """A list of Amazon Resource Names (ARNs) for the OpenSearch collections that are associated with the direct query
    data source."""

    data_source_access_policy: Optional[str] = Field(default=UNSET, alias="DataSourceAccessPolicy")
    """The IAM access policy document that defines the permissions for accessing the direct query data source. Returns
    the current policy configuration in JSON format, or null if no custom policy is configured."""

    data_source_arn: Optional[str] = Field(default=UNSET, alias="DataSourceArn")
    """The unique, system-generated identifier that represents the data source."""


class GetDirectQueryDataSourceResponseDict(TypedDict):
    data_source_name: NotRequired[str]
    data_source_type: NotRequired[DirectQueryDataSourceTypeDict]
    description: NotRequired[str]
    open_search_arns: NotRequired[list[str]]
    data_source_access_policy: NotRequired[str]
    data_source_arn: NotRequired[str]
