from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessPolicyStats(SdkBaseModel):
    data_policy_count: Optional[int] = Field(default=UNSET, alias="DataPolicyCount")
    """The number of data access policies in the current account."""


class AccessPolicyStatsDict(TypedDict):
    data_policy_count: NotRequired[int]
