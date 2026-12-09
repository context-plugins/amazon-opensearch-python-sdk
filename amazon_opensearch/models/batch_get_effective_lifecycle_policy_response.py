from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .effective_lifecycle_policy_detail import EffectiveLifecyclePolicyDetail, EffectiveLifecyclePolicyDetailDict
from .effective_lifecycle_policy_error_detail import (
    EffectiveLifecyclePolicyErrorDetail,
    EffectiveLifecyclePolicyErrorDetailDict,
)


class BatchGetEffectiveLifecyclePolicyResponse(SdkBaseModel):
    effective_lifecycle_policy_details: Optional[list[EffectiveLifecyclePolicyDetail]] = Field(
        default=UNSET, alias="effectiveLifecyclePolicyDetails"
    )
    """A list of lifecycle policies applied to the OpenSearch Serverless indexes."""

    effective_lifecycle_policy_error_details: Optional[list[EffectiveLifecyclePolicyErrorDetail]] = Field(
        default=UNSET, alias="effectiveLifecyclePolicyErrorDetails"
    )
    """A list of resources for which retrieval failed."""


class BatchGetEffectiveLifecyclePolicyResponseDict(TypedDict):
    effective_lifecycle_policy_details: NotRequired[list[EffectiveLifecyclePolicyDetailDict]]
    effective_lifecycle_policy_error_details: NotRequired[list[EffectiveLifecyclePolicyErrorDetailDict]]
