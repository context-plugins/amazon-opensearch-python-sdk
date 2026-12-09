from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy_detail import LifecyclePolicyDetail, LifecyclePolicyDetailDict
from .lifecycle_policy_error_detail import LifecyclePolicyErrorDetail, LifecyclePolicyErrorDetailDict


class BatchGetLifecyclePolicyResponse(SdkBaseModel):
    lifecycle_policy_details: Optional[list[LifecyclePolicyDetail]] = Field(
        default=UNSET, alias="lifecyclePolicyDetails"
    )
    """A list of lifecycle policies matched to the input policy name and policy type."""

    lifecycle_policy_error_details: Optional[list[LifecyclePolicyErrorDetail]] = Field(
        default=UNSET, alias="lifecyclePolicyErrorDetails"
    )
    """A list of lifecycle policy names and policy types for which retrieval failed."""


class BatchGetLifecyclePolicyResponseDict(TypedDict):
    lifecycle_policy_details: NotRequired[list[LifecyclePolicyDetailDict]]
    lifecycle_policy_error_details: NotRequired[list[LifecyclePolicyErrorDetailDict]]
