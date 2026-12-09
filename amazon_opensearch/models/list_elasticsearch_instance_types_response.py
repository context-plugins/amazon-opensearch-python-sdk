from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.elasticsearch_instance_type_list_elasticsearch_instance_types_response import (
    ElasticsearchInstanceTypeListElasticsearchInstanceTypesResponseOrStr,
)


class ListElasticsearchInstanceTypesResponse(SdkBaseModel):
    elasticsearch_instance_types: Optional[
        list[ElasticsearchInstanceTypeListElasticsearchInstanceTypesResponseOrStr]
    ] = Field(default=UNSET, alias="ElasticsearchInstanceTypes")
    """List of instance types supported by Amazon Elasticsearch service for given ElasticsearchVersion"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """In case if there are more results available NextToken would be present, make further request to the same API with
    received NextToken to paginate remaining results."""


class ListElasticsearchInstanceTypesResponseDict(TypedDict):
    elasticsearch_instance_types: NotRequired[
        list[ElasticsearchInstanceTypeListElasticsearchInstanceTypesResponseOrStr]
    ]
    next_token: NotRequired[str]
