from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutResourcePolicyResponse(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource."""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The resource-based policy document that was attached to the resource."""


class PutResourcePolicyResponseDict(TypedDict):
    resource_arn: NotRequired[str]
    policy: NotRequired[str]
