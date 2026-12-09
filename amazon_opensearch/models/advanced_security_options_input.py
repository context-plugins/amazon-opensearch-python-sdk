from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_federation_options_input import IamFederationOptionsInput, IamFederationOptionsInputDict
from .jwt_options_input import JwtOptionsInput, JwtOptionsInputDict
from .master_user_options import MasterUserOptions, MasterUserOptionsDict
from .saml_options_input import SamlOptionsInput, SamlOptionsInputDict


class AdvancedSecurityOptionsInput(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True to enable fine-grained access control."""

    internal_user_database_enabled: Optional[bool] = Field(default=UNSET, alias="InternalUserDatabaseEnabled")
    """True to enable the internal user database."""

    master_user_options: Optional[MasterUserOptions] = Field(default=UNSET, alias="MasterUserOptions")
    saml_options: Optional[SamlOptionsInput] = Field(default=UNSET, alias="SAMLOptions")
    jwt_options: Optional[JwtOptionsInput] = Field(default=UNSET, alias="JWTOptions")
    iam_federation_options: Optional[IamFederationOptionsInput] = Field(default=UNSET, alias="IAMFederationOptions")
    anonymous_auth_enabled: Optional[bool] = Field(default=UNSET, alias="AnonymousAuthEnabled")
    """True to enable a 30-day migration period during which administrators can create role mappings. Only necessary
    when enabling fine-grained access control on an existing domain."""


class AdvancedSecurityOptionsInputDict(TypedDict):
    enabled: NotRequired[bool]
    internal_user_database_enabled: NotRequired[bool]
    master_user_options: NotRequired[MasterUserOptionsDict]
    saml_options: NotRequired[SamlOptionsInputDict]
    jwt_options: NotRequired[JwtOptionsInputDict]
    iam_federation_options: NotRequired[IamFederationOptionsInputDict]
    anonymous_auth_enabled: NotRequired[bool]
