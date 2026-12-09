from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy_detail import LifecyclePolicyDetail, LifecyclePolicyDetailDict


class CreateLifecyclePolicyResponse(SdkBaseModel):
    lifecycle_policy_detail: Optional[LifecyclePolicyDetail] = Field(default=UNSET, alias="lifecyclePolicyDetail")


class CreateLifecyclePolicyResponseDict(TypedDict):
    lifecycle_policy_detail: NotRequired[LifecyclePolicyDetailDict]
