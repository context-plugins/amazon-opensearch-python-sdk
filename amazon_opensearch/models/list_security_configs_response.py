from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_config_summary import SecurityConfigSummary, SecurityConfigSummaryDict


class ListSecurityConfigsResponse(SdkBaseModel):
    security_config_summaries: Optional[list[SecurityConfigSummary]] = Field(
        default=UNSET, alias="securityConfigSummaries"
    )
    """Details about the security configurations in your account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page."""


class ListSecurityConfigsResponseDict(TypedDict):
    security_config_summaries: NotRequired[list[SecurityConfigSummaryDict]]
    next_token: NotRequired[str]
