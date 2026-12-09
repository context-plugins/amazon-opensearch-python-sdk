from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_policy_detail import SecurityPolicyDetail, SecurityPolicyDetailDict


class GetSecurityPolicyResponse(SdkBaseModel):
    security_policy_detail: Optional[SecurityPolicyDetail] = Field(default=UNSET, alias="securityPolicyDetail")


class GetSecurityPolicyResponseDict(TypedDict):
    security_policy_detail: NotRequired[SecurityPolicyDetailDict]
