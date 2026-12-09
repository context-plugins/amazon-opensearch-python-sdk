from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.roles_key import RolesKeyOrStr
from .enums.subject_key import SubjectKeyOrStr


class IdentityCenterOptionsInput(SdkBaseModel):
    enabled_api_access: Optional[bool] = Field(default=UNSET, alias="EnabledAPIAccess")
    """Indicates whether IAM Identity Center is enabled for API access in Amazon OpenSearch Service."""

    identity_center_instance_arn: Optional[str] = Field(default=UNSET, alias="IdentityCenterInstanceARN")
    """The ARN of the IAM Identity Center instance used to create an OpenSearch UI application that uses IAM Identity
    Center for authentication."""

    identity_center_instance_region: Optional[str] = Field(default=UNSET, alias="IdentityCenterInstanceRegion")
    """The Region of the IAM Identity Center instance."""

    subject_key: Optional[SubjectKeyOrStr] = Field(default=UNSET, alias="SubjectKey")
    """Specifies the attribute that contains the subject identifier (such as username, user ID, or email) in IAM
    Identity Center."""

    roles_key: Optional[RolesKeyOrStr] = Field(default=UNSET, alias="RolesKey")
    """Specifies the attribute that contains the backend role identifier (such as group name or group ID) in IAM
    Identity Center."""


class IdentityCenterOptionsInputDict(TypedDict):
    enabled_api_access: NotRequired[bool]
    identity_center_instance_arn: NotRequired[str]
    identity_center_instance_region: NotRequired[str]
    subject_key: NotRequired[SubjectKeyOrStr]
    roles_key: NotRequired[RolesKeyOrStr]
