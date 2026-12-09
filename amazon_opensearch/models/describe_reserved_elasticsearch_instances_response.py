from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_elasticsearch_instance import ReservedElasticsearchInstance, ReservedElasticsearchInstanceDict


class DescribeReservedElasticsearchInstancesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Provides an identifier to allow retrieval of paginated results."""

    reserved_elasticsearch_instances: Optional[list[ReservedElasticsearchInstance]] = Field(
        default=UNSET, alias="ReservedElasticsearchInstances"
    )
    """List of reserved Elasticsearch instances."""


class DescribeReservedElasticsearchInstancesResponseDict(TypedDict):
    next_token: NotRequired[str]
    reserved_elasticsearch_instances: NotRequired[list[ReservedElasticsearchInstanceDict]]
