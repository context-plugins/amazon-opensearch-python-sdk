from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamIdentityCenterOptionsInput(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Specifies whether IAM Identity Center is enabled or disabled."""

    iam_identity_center_instance_arn: Optional[str] = Field(default=UNSET, alias="iamIdentityCenterInstanceArn")
    iam_role_for_identity_center_application_arn: Optional[str] = Field(
        default=UNSET, alias="iamRoleForIdentityCenterApplicationArn"
    )
    """The ARN of the IAM role associated with the IAM Identity Center application."""


class IamIdentityCenterOptionsInputDict(TypedDict):
    enabled: NotRequired[bool]
    iam_identity_center_instance_arn: NotRequired[str]
    iam_role_for_identity_center_application_arn: NotRequired[str]
