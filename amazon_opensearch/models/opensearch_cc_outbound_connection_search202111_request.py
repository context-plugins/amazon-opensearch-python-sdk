from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class OpensearchCcOutboundConnectionSearch202111Request(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """List of filter names and values that you can use for requests."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the
    next page of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If your initial DescribeOutboundConnections operation returns a nextToken, you can include the returned nextToken
    in subsequent DescribeOutboundConnections operations, which returns results in the next page."""


class OpensearchCcOutboundConnectionSearch202111RequestDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
