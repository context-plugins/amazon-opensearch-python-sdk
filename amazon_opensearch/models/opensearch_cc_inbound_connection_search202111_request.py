from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class OpensearchCcInboundConnectionSearch202111Request(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """A list of filters used to match properties for inbound cross-cluster connections."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the
    next page of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If your initial DescribeInboundConnections operation returns a nextToken, you can include the returned nextToken
    in subsequent DescribeInboundConnections operations, which returns results in the next page."""


class OpensearchCcInboundConnectionSearch202111RequestDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
