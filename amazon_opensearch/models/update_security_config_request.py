from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_federation_config_options import IamFederationConfigOptions, IamFederationConfigOptionsDict
from .saml_config_options import SamlConfigOptions, SamlConfigOptionsDict
from .update_iam_identity_center_config_options import (
    UpdateIamIdentityCenterConfigOptions,
    UpdateIamIdentityCenterConfigOptionsDict,
)


class UpdateSecurityConfigRequest(SdkBaseModel):
    id: str
    """The security configuration identifier. For SAML the ID will be saml/&lt;accountId&gt;/&lt;idpProviderName&gt;.
    For example, saml/123456789123/OKTADev."""

    config_version: str = Field(alias="configVersion")
    """The version of the security configuration to be updated. You can find the most recent version of a security
    configuration using the GetSecurityPolicy command."""

    description: Optional[str] = UNSET
    """A description of the security configuration."""

    saml_options: Optional[SamlConfigOptions] = Field(default=UNSET, alias="samlOptions")
    iam_identity_center_options_updates: Optional[UpdateIamIdentityCenterConfigOptions] = Field(
        default=UNSET, alias="iamIdentityCenterOptionsUpdates"
    )
    iam_federation_options: Optional[IamFederationConfigOptions] = Field(default=UNSET, alias="iamFederationOptions")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class UpdateSecurityConfigRequestDict(TypedDict):
    id: str
    config_version: str
    description: NotRequired[str]
    saml_options: NotRequired[SamlConfigOptionsDict]
    iam_identity_center_options_updates: NotRequired[UpdateIamIdentityCenterConfigOptionsDict]
    iam_federation_options: NotRequired[IamFederationConfigOptionsDict]
    client_token: NotRequired[str]
