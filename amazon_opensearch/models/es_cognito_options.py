from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsCognitoOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies the option to enable Cognito for Kibana authentication."""

    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """Specifies the Cognito user pool ID for Kibana authentication."""

    identity_pool_id: Optional[str] = Field(default=UNSET, alias="IdentityPoolId")
    """Specifies the Cognito identity pool ID for Kibana authentication."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """Specifies the role ARN that provides Elasticsearch permissions for accessing Cognito resources."""


class EsCognitoOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    user_pool_id: NotRequired[str]
    identity_pool_id: NotRequired[str]
    role_arn: NotRequired[str]
