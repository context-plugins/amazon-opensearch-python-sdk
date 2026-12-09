from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityPolicyStats(SdkBaseModel):
    encryption_policy_count: Optional[int] = Field(default=UNSET, alias="EncryptionPolicyCount")
    """The number of encryption policies in the current account."""

    network_policy_count: Optional[int] = Field(default=UNSET, alias="NetworkPolicyCount")
    """The number of network policies in the current account."""


class SecurityPolicyStatsDict(TypedDict):
    encryption_policy_count: NotRequired[int]
    network_policy_count: NotRequired[int]
