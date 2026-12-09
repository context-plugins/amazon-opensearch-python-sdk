from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CognitoOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Whether to enable or disable Amazon Cognito authentication for OpenSearch Dashboards."""

    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The Amazon Cognito user pool ID that you want OpenSearch Service to use for OpenSearch Dashboards
    authentication."""

    identity_pool_id: Optional[str] = Field(default=UNSET, alias="IdentityPoolId")
    """The Amazon Cognito identity pool ID that you want OpenSearch Service to use for OpenSearch Dashboards
    authentication."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The AmazonOpenSearchServiceCognitoAccess role that allows OpenSearch Service to configure your user pool and
    identity pool."""


class CognitoOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    user_pool_id: NotRequired[str]
    identity_pool_id: NotRequired[str]
    role_arn: NotRequired[str]
