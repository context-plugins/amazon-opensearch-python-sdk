from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamIdentityCenterConfigOptions(SdkBaseModel):
    instance_arn: Optional[str] = Field(default=UNSET, alias="instanceArn")
    """The ARN of the IAM Identity Center instance used to integrate with OpenSearch Serverless."""

    application_arn: Optional[str] = Field(default=UNSET, alias="applicationArn")
    """The ARN of the IAM Identity Center application used to integrate with OpenSearch Serverless."""

    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    """The name of the IAM Identity Center application used to integrate with OpenSearch Serverless."""

    application_description: Optional[str] = Field(default=UNSET, alias="applicationDescription")
    """The description of the IAM Identity Center application used to integrate with OpenSearch Serverless."""

    user_attribute: Optional[str] = Field(default=UNSET, alias="userAttribute")
    """The user attribute for this IAM Identity Center integration. Defaults to UserId"""

    group_attribute: Optional[str] = Field(default=UNSET, alias="groupAttribute")
    """The group attribute for this IAM Identity Center integration. Defaults to GroupId."""


class IamIdentityCenterConfigOptionsDict(TypedDict):
    instance_arn: NotRequired[str]
    application_arn: NotRequired[str]
    application_name: NotRequired[str]
    application_description: NotRequired[str]
    user_attribute: NotRequired[str]
    group_attribute: NotRequired[str]
