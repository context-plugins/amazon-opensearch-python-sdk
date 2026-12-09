from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_master_user_options import EsMasterUserOptions, EsMasterUserOptionsDict
from .es_saml_options_input import EsSamlOptionsInput, EsSamlOptionsInputDict


class EsAdvancedSecurityOptionsInput(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True if advanced security is enabled."""

    internal_user_database_enabled: Optional[bool] = Field(default=UNSET, alias="InternalUserDatabaseEnabled")
    """True if the internal user database is enabled."""

    master_user_options: Optional[EsMasterUserOptions] = Field(default=UNSET, alias="MasterUserOptions")
    saml_options: Optional[EsSamlOptionsInput] = Field(default=UNSET, alias="SAMLOptions")
    anonymous_auth_enabled: Optional[bool] = Field(default=UNSET, alias="AnonymousAuthEnabled")
    """True if Anonymous auth is enabled. Anonymous auth can be enabled only when AdvancedSecurity is enabled on
    existing domains."""


class EsAdvancedSecurityOptionsInputDict(TypedDict):
    enabled: NotRequired[bool]
    internal_user_database_enabled: NotRequired[bool]
    master_user_options: NotRequired[EsMasterUserOptionsDict]
    saml_options: NotRequired[EsSamlOptionsInputDict]
    anonymous_auth_enabled: NotRequired[bool]
