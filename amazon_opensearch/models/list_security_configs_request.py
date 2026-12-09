from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListSecurityConfigsRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of security configuration."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If your initial ListSecurityConfigs operation returns a nextToken, you can include the returned nextToken in
    subsequent ListSecurityConfigs operations, which returns results in the next page."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the
    next page of results. The default is 20."""


class ListSecurityConfigsRequestDict(TypedDict):
    type_: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
