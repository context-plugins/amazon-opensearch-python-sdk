from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamIdentityCenterOptions(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Indicates whether IAM Identity Center is enabled for the OpenSearch application."""

    iam_identity_center_instance_arn: Optional[str] = Field(default=UNSET, alias="iamIdentityCenterInstanceArn")
    iam_role_for_identity_center_application_arn: Optional[str] = Field(
        default=UNSET, alias="iamRoleForIdentityCenterApplicationArn"
    )
    """The Amazon Resource Name (ARN) of the IAM role assigned to the IAM Identity Center application for the OpenSearch
    application."""

    iam_identity_center_application_arn: Optional[str] = Field(default=UNSET, alias="iamIdentityCenterApplicationArn")


class IamIdentityCenterOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    iam_identity_center_instance_arn: NotRequired[str]
    iam_role_for_identity_center_application_arn: NotRequired[str]
    iam_identity_center_application_arn: NotRequired[str]
