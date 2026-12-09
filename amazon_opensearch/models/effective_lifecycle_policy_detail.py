from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EffectiveLifecyclePolicyDetail(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of lifecycle policy."""

    resource: Optional[str] = UNSET
    """The name of the OpenSearch Serverless index resource."""

    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """The name of the lifecycle policy."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type of OpenSearch Serverless resource. Currently, the only supported resource is index."""

    retention_period: Optional[str] = Field(default=UNSET, alias="retentionPeriod")
    """The minimum number of index retention in days or hours. This is an optional parameter that will return only if
    it’s set."""

    no_min_retention_period: Optional[bool] = Field(default=UNSET, alias="noMinRetentionPeriod")
    """The minimum number of index retention days set. That is an optional param that will return as true if the minimum
    number of days or hours is not set to a index resource."""


class EffectiveLifecyclePolicyDetailDict(TypedDict):
    type_: NotRequired[str]
    resource: NotRequired[str]
    policy_name: NotRequired[str]
    resource_type: NotRequired[str]
    retention_period: NotRequired[str]
    no_min_retention_period: NotRequired[bool]
