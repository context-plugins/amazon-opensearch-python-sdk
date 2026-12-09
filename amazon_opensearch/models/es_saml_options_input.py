from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_saml_idp import EsSamlIdp, EsSamlIdpDict


class EsSamlOptionsInput(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True if SAML is enabled."""

    idp: Optional[EsSamlIdp] = Field(default=UNSET, alias="Idp")
    master_user_name: Optional[str] = Field(default=UNSET, alias="MasterUserName")
    """The SAML master username, which is stored in the Amazon Elasticsearch Service domain's internal database."""

    master_backend_role: Optional[str] = Field(default=UNSET, alias="MasterBackendRole")
    """The backend role to which the SAML master user is mapped to."""

    subject_key: Optional[str] = Field(default=UNSET, alias="SubjectKey")
    """The key to use for matching the SAML Subject attribute."""

    roles_key: Optional[str] = Field(default=UNSET, alias="RolesKey")
    """The key to use for matching the SAML Roles attribute."""

    session_timeout_minutes: Optional[int] = Field(default=UNSET, alias="SessionTimeoutMinutes")
    """The duration, in minutes, after which a user session becomes inactive. Acceptable values are between 1 and 1440,
    and the default value is 60."""


class EsSamlOptionsInputDict(TypedDict):
    enabled: NotRequired[bool]
    idp: NotRequired[EsSamlIdpDict]
    master_user_name: NotRequired[str]
    master_backend_role: NotRequired[str]
    subject_key: NotRequired[str]
    roles_key: NotRequired[str]
    session_timeout_minutes: NotRequired[int]
