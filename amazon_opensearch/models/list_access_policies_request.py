from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAccessPoliciesRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of access policy."""

    resource: Optional[list[str]] = UNSET
    """Resource filters (can be collections or indexes) that policies can apply to."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If your initial ListAccessPolicies operation returns a nextToken, you can include the returned nextToken in
    subsequent ListAccessPolicies operations, which returns results in the next page."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the
    next page of results. The default is 20."""


class ListAccessPoliciesRequestDict(TypedDict):
    type_: str
    resource: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
