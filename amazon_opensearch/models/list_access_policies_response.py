from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_policy_summary import AccessPolicySummary, AccessPolicySummaryDict


class ListAccessPoliciesResponse(SdkBaseModel):
    access_policy_summaries: Optional[list[AccessPolicySummary]] = Field(default=UNSET, alias="accessPolicySummaries")
    """Details about the requested access policies."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""


class ListAccessPoliciesResponseDict(TypedDict):
    access_policy_summaries: NotRequired[list[AccessPolicySummaryDict]]
    next_token: NotRequired[str]
