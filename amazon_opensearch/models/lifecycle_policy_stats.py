from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifecyclePolicyStats(SdkBaseModel):
    retention_policy_count: Optional[int] = Field(default=UNSET, alias="RetentionPolicyCount")
    """The number of retention lifecycle policies in the current account."""


class LifecyclePolicyStatsDict(TypedDict):
    retention_policy_count: NotRequired[int]
