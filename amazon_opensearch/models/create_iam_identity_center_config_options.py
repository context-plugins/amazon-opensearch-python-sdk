from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateIamIdentityCenterConfigOptions(SdkBaseModel):
    instance_arn: str = Field(alias="instanceArn")
    """The ARN of the IAM Identity Center instance used to integrate with OpenSearch Serverless."""

    user_attribute: Optional[str] = Field(default=UNSET, alias="userAttribute")
    """The user attribute for this IAM Identity Center integration. Defaults to UserId."""

    group_attribute: Optional[str] = Field(default=UNSET, alias="groupAttribute")
    """The group attribute for this IAM Identity Center integration. Defaults to GroupId."""


class CreateIamIdentityCenterConfigOptionsDict(TypedDict):
    instance_arn: str
    user_attribute: NotRequired[str]
    group_attribute: NotRequired[str]
