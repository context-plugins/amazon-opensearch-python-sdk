from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy_summary import LifecyclePolicySummary, LifecyclePolicySummaryDict


class ListLifecyclePoliciesResponse(SdkBaseModel):
    lifecycle_policy_summaries: Optional[list[LifecyclePolicySummary]] = Field(
        default=UNSET, alias="lifecyclePolicySummaries"
    )
    """Details about the requested lifecycle policies."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""


class ListLifecyclePoliciesResponseDict(TypedDict):
    lifecycle_policy_summaries: NotRequired[list[LifecyclePolicySummaryDict]]
    next_token: NotRequired[str]
