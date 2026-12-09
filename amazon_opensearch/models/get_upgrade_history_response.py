from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .upgrade_history import UpgradeHistory, UpgradeHistoryDict


class GetUpgradeHistoryResponse(SdkBaseModel):
    upgrade_histories: Optional[list[UpgradeHistory]] = Field(default=UNSET, alias="UpgradeHistories")
    """A list of objects corresponding to each upgrade or upgrade eligibility check performed on a domain."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class GetUpgradeHistoryResponseDict(TypedDict):
    upgrade_histories: NotRequired[list[UpgradeHistoryDict]]
    next_token: NotRequired[str]
