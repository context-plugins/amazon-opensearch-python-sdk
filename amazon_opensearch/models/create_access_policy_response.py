from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_policy_detail import AccessPolicyDetail, AccessPolicyDetailDict


class CreateAccessPolicyResponse(SdkBaseModel):
    access_policy_detail: Optional[AccessPolicyDetail] = Field(default=UNSET, alias="accessPolicyDetail")


class CreateAccessPolicyResponseDict(TypedDict):
    access_policy_detail: NotRequired[AccessPolicyDetailDict]
