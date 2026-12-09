from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_filter import EsFilter, EsFilterDict


class EsCcsOutboundConnectionSearch201511Request(SdkBaseModel):
    filters: Optional[list[EsFilter]] = Field(default=UNSET, alias="Filters")
    """A list of filters used to match properties for outbound cross-cluster search connection. Available Filter names
    for this operation are: cross-cluster-search-connection-id destination-domain-info.domain-name
    destination-domain-info.owner-id destination-domain-info.region source-domain-info.domain-name"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Set this value to limit the number of results returned. If not specified, defaults to 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """NextToken is sent in case the earlier API call results contain the NextToken. It is used for pagination."""


class EsCcsOutboundConnectionSearch201511RequestDict(TypedDict):
    filters: NotRequired[list[EsFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
