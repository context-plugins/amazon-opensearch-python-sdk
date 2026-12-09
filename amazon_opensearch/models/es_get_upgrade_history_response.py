from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_upgrade_history import EsUpgradeHistory, EsUpgradeHistoryDict


class EsGetUpgradeHistoryResponse(SdkBaseModel):
    upgrade_histories: Optional[list[EsUpgradeHistory]] = Field(default=UNSET, alias="UpgradeHistories")
    """A list of UpgradeHistory objects corresponding to each Upgrade or Upgrade Eligibility Check performed on a domain
    returned as part of GetUpgradeHistoryResponse object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Pagination token that needs to be supplied to the next call to get the next page of results"""


class EsGetUpgradeHistoryResponseDict(TypedDict):
    upgrade_histories: NotRequired[list[EsUpgradeHistoryDict]]
    next_token: NotRequired[str]
