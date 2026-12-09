from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.roles_key import RolesKeyOrStr
from .enums.subject_key import SubjectKeyOrStr


class IdentityCenterOptions(SdkBaseModel):
    enabled_api_access: Optional[bool] = Field(default=UNSET, alias="EnabledAPIAccess")
    """Indicates whether IAM Identity Center is enabled for the application."""

    identity_center_instance_arn: Optional[str] = Field(default=UNSET, alias="IdentityCenterInstanceARN")
    """The Amazon Resource Name (ARN) of the IAM Identity Center instance."""

    identity_center_instance_region: Optional[str] = Field(default=UNSET, alias="IdentityCenterInstanceRegion")
    """The Region of the IAM Identity Center instance."""

    subject_key: Optional[SubjectKeyOrStr] = Field(default=UNSET, alias="SubjectKey")
    """Specifies the attribute that contains the subject identifier (such as username, user ID, or email) in IAM
    Identity Center."""

    roles_key: Optional[RolesKeyOrStr] = Field(default=UNSET, alias="RolesKey")
    """Specifies the attribute that contains the backend role identifier (such as group name or group ID) in IAM
    Identity Center."""

    identity_center_application_arn: Optional[str] = Field(default=UNSET, alias="IdentityCenterApplicationARN")
    """The ARN of the IAM Identity Center application that integrates with Amazon OpenSearch Service."""

    identity_store_id: Optional[str] = Field(default=UNSET, alias="IdentityStoreId")
    """The identifier of the IAM Identity Store."""


class IdentityCenterOptionsDict(TypedDict):
    enabled_api_access: NotRequired[bool]
    identity_center_instance_arn: NotRequired[str]
    identity_center_instance_region: NotRequired[str]
    subject_key: NotRequired[SubjectKeyOrStr]
    roles_key: NotRequired[RolesKeyOrStr]
    identity_center_application_arn: NotRequired[str]
    identity_store_id: NotRequired[str]
