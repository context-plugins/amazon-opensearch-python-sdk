from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_type_details import InstanceTypeDetails, InstanceTypeDetailsDict


class ListInstanceTypeDetailsResponse(SdkBaseModel):
    instance_type_details: Optional[list[InstanceTypeDetails]] = Field(default=UNSET, alias="InstanceTypeDetails")
    """Lists all supported instance types and features for the given OpenSearch or Elasticsearch version."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class ListInstanceTypeDetailsResponseDict(TypedDict):
    instance_type_details: NotRequired[list[InstanceTypeDetailsDict]]
    next_token: NotRequired[str]
