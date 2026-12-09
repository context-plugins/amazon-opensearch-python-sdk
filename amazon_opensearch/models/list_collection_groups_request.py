from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCollectionGroupsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If your initial ListCollectionGroups operation returns a nextToken, you can include the returned nextToken in
    subsequent ListCollectionGroups operations, which returns results in the next page."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return. Default is 20. You can use nextToken to get the next page of results."""


class ListCollectionGroupsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
