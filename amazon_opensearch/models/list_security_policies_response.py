from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_policy_summary import SecurityPolicySummary, SecurityPolicySummaryDict


class ListSecurityPoliciesResponse(SdkBaseModel):
    security_policy_summaries: Optional[list[SecurityPolicySummary]] = Field(
        default=UNSET, alias="securityPolicySummaries"
    )
    """Details about the security policies in your account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""


class ListSecurityPoliciesResponseDict(TypedDict):
    security_policy_summaries: NotRequired[list[SecurityPolicySummaryDict]]
    next_token: NotRequired[str]
