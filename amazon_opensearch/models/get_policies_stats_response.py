from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_policy_stats import AccessPolicyStats, AccessPolicyStatsDict
from .lifecycle_policy_stats import LifecyclePolicyStats, LifecyclePolicyStatsDict
from .security_config_stats import SecurityConfigStats, SecurityConfigStatsDict
from .security_policy_stats import SecurityPolicyStats, SecurityPolicyStatsDict


class GetPoliciesStatsResponse(SdkBaseModel):
    access_policy_stats: Optional[AccessPolicyStats] = Field(default=UNSET, alias="AccessPolicyStats")
    security_policy_stats: Optional[SecurityPolicyStats] = Field(default=UNSET, alias="SecurityPolicyStats")
    security_config_stats: Optional[SecurityConfigStats] = Field(default=UNSET, alias="SecurityConfigStats")
    lifecycle_policy_stats: Optional[LifecyclePolicyStats] = Field(default=UNSET, alias="LifecyclePolicyStats")
    total_policy_count: Optional[int] = Field(default=UNSET, alias="TotalPolicyCount")
    """The total number of OpenSearch Serverless security policies and configurations in your account."""


class GetPoliciesStatsResponseDict(TypedDict):
    access_policy_stats: NotRequired[AccessPolicyStatsDict]
    security_policy_stats: NotRequired[SecurityPolicyStatsDict]
    security_config_stats: NotRequired[SecurityConfigStatsDict]
    lifecycle_policy_stats: NotRequired[LifecyclePolicyStatsDict]
    total_policy_count: NotRequired[int]
