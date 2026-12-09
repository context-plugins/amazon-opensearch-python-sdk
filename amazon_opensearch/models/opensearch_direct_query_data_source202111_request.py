from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .direct_query_data_source_type import DirectQueryDataSourceType, DirectQueryDataSourceTypeDict
from .tag_model import TagModel, TagModelDict


class OpensearchDirectQueryDataSource202111Request(SdkBaseModel):
    data_source_name: str = Field(alias="DataSourceName")
    """A unique, user-defined label to identify the data source within your OpenSearch Service environment."""

    data_source_type: DirectQueryDataSourceType = Field(alias="DataSourceType")
    """Exactly one member is set."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional text field for providing additional context and details about the data source."""

    open_search_arns: Optional[list[str]] = Field(default=UNSET, alias="OpenSearchArns")
    """An optional list of Amazon Resource Names (ARNs) for the OpenSearch collections that are associated with the
    direct query data source. This field is required for CloudWatchLogs and SecurityLake datasource types."""

    data_source_access_policy: Optional[str] = Field(default=UNSET, alias="DataSourceAccessPolicy")
    """An optional IAM access policy document that defines the permissions for accessing the data source. The policy
    document must be in valid JSON format and follow IAM policy syntax."""

    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")


class OpensearchDirectQueryDataSource202111RequestDict(TypedDict):
    data_source_name: str
    data_source_type: DirectQueryDataSourceTypeDict
    description: NotRequired[str]
    open_search_arns: NotRequired[list[str]]
    data_source_access_policy: NotRequired[str]
    tag_list: NotRequired[list[TagModelDict]]
