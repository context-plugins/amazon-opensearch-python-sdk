from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_elasticsearch_instance_offering import (
    ReservedElasticsearchInstanceOffering,
    ReservedElasticsearchInstanceOfferingDict,
)


class DescribeReservedElasticsearchInstanceOfferingsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Provides an identifier to allow retrieval of paginated results."""

    reserved_elasticsearch_instance_offerings: Optional[list[ReservedElasticsearchInstanceOffering]] = Field(
        default=UNSET, alias="ReservedElasticsearchInstanceOfferings"
    )
    """List of reserved Elasticsearch instance offerings"""


class DescribeReservedElasticsearchInstanceOfferingsResponseDict(TypedDict):
    next_token: NotRequired[str]
    reserved_elasticsearch_instance_offerings: NotRequired[list[ReservedElasticsearchInstanceOfferingDict]]
