from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saml_idp import SamlIdp, SamlIdpDict


class SamlOptionsInput(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True to enable SAML authentication for a domain."""

    idp: Optional[SamlIdp] = Field(default=UNSET, alias="Idp")
    master_user_name: Optional[str] = Field(default=UNSET, alias="MasterUserName")
    """The SAML master user name, which is stored in the domain's internal user database."""

    master_backend_role: Optional[str] = Field(default=UNSET, alias="MasterBackendRole")
    """The backend role that the SAML master user is mapped to."""

    subject_key: Optional[str] = Field(default=UNSET, alias="SubjectKey")
    """Element of the SAML assertion to use for the user name. Default is NameID."""

    roles_key: Optional[str] = Field(default=UNSET, alias="RolesKey")
    """Element of the SAML assertion to use for backend roles. Default is roles."""

    session_timeout_minutes: Optional[int] = Field(default=UNSET, alias="SessionTimeoutMinutes")
    """The duration, in minutes, after which a user session becomes inactive. Acceptable values are between 1 and 1440,
    and the default value is 60."""


class SamlOptionsInputDict(TypedDict):
    enabled: NotRequired[bool]
    idp: NotRequired[SamlIdpDict]
    master_user_name: NotRequired[str]
    master_backend_role: NotRequired[str]
    subject_key: NotRequired[str]
    roles_key: NotRequired[str]
    session_timeout_minutes: NotRequired[int]
