from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLifecyclePoliciesRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of lifecycle policy."""

    resources: Optional[list[str]] = UNSET
    """Resource filters that policies can apply to. Currently, the only supported resource type is index."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If your initial ListLifecyclePolicies operation returns a nextToken, you can include the returned nextToken in
    subsequent ListLifecyclePolicies operations, which returns results in the next page."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """An optional parameter that specifies the maximum number of results to return. You can use use nextToken to get
    the next page of results. The default is 10."""


class ListLifecyclePoliciesRequestDict(TypedDict):
    type_: str
    resources: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
