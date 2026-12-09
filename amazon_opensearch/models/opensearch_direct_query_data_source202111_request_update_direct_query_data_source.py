from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .direct_query_data_source_type import DirectQueryDataSourceType, DirectQueryDataSourceTypeDict


class OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource(SdkBaseModel):
    data_source_type: DirectQueryDataSourceType = Field(alias="DataSourceType")
    """Exactly one member is set."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional text field for providing additional context and details about the data source."""

    open_search_arns: Optional[list[str]] = Field(default=UNSET, alias="OpenSearchArns")
    """An optional list of Amazon Resource Names (ARNs) for the OpenSearch collections that are associated with the
    direct query data source. This field is required for CloudWatchLogs and SecurityLake datasource types."""

    data_source_access_policy: Optional[str] = Field(default=UNSET, alias="DataSourceAccessPolicy")
    """An optional IAM access policy document that defines the updated permissions for accessing the direct query data
    source. The policy document must be in valid JSON format and follow IAM policy syntax. If not specified, the
    existing access policy if present remains unchanged."""


class OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict(TypedDict):
    data_source_type: DirectQueryDataSourceTypeDict
    description: NotRequired[str]
    open_search_arns: NotRequired[list[str]]
    data_source_access_policy: NotRequired[str]
