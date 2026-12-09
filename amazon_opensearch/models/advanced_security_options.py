from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .iam_federation_options_output import IamFederationOptionsOutput, IamFederationOptionsOutputDict
from .jwt_options_output import JwtOptionsOutput, JwtOptionsOutputDict
from .saml_options_output import SamlOptionsOutput, SamlOptionsOutputDict


class AdvancedSecurityOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True if fine-grained access control is enabled."""

    internal_user_database_enabled: Optional[bool] = Field(default=UNSET, alias="InternalUserDatabaseEnabled")
    """True if the internal user database is enabled."""

    saml_options: Optional[SamlOptionsOutput] = Field(default=UNSET, alias="SAMLOptions")
    jwt_options: Optional[JwtOptionsOutput] = Field(default=UNSET, alias="JWTOptions")
    iam_federation_options: Optional[IamFederationOptionsOutput] = Field(default=UNSET, alias="IAMFederationOptions")
    anonymous_auth_disable_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AnonymousAuthDisableDate")
    """Date and time when the migration period will be disabled. Only necessary when enabling fine-grained access
    control on an existing domain."""

    anonymous_auth_enabled: Optional[bool] = Field(default=UNSET, alias="AnonymousAuthEnabled")
    """True if a 30-day migration period is enabled, during which administrators can create role mappings. Only
    necessary when enabling fine-grained access control on an existing domain."""


class AdvancedSecurityOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    internal_user_database_enabled: NotRequired[bool]
    saml_options: NotRequired[SamlOptionsOutputDict]
    jwt_options: NotRequired[JwtOptionsOutputDict]
    iam_federation_options: NotRequired[IamFederationOptionsOutputDict]
    anonymous_auth_disable_date: NotRequired[RFC3339DateTime]
    anonymous_auth_enabled: NotRequired[bool]
