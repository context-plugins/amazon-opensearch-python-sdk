from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .es_saml_options_output import EsSamlOptionsOutput, EsSamlOptionsOutputDict


class EsAdvancedSecurityOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True if advanced security is enabled."""

    internal_user_database_enabled: Optional[bool] = Field(default=UNSET, alias="InternalUserDatabaseEnabled")
    """True if the internal user database is enabled."""

    saml_options: Optional[EsSamlOptionsOutput] = Field(default=UNSET, alias="SAMLOptions")
    anonymous_auth_disable_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AnonymousAuthDisableDate")
    """Specifies the Anonymous Auth Disable Date when Anonymous Auth is enabled."""

    anonymous_auth_enabled: Optional[bool] = Field(default=UNSET, alias="AnonymousAuthEnabled")
    """True if Anonymous auth is enabled. Anonymous auth can be enabled only when AdvancedSecurity is enabled on
    existing domains."""


class EsAdvancedSecurityOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    internal_user_database_enabled: NotRequired[bool]
    saml_options: NotRequired[EsSamlOptionsOutputDict]
    anonymous_auth_disable_date: NotRequired[RFC3339DateTime]
    anonymous_auth_enabled: NotRequired[bool]
