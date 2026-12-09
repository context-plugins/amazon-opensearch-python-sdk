from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_iam_identity_center_config_options import (
    CreateIamIdentityCenterConfigOptions,
    CreateIamIdentityCenterConfigOptionsDict,
)
from .iam_federation_config_options import IamFederationConfigOptions, IamFederationConfigOptionsDict
from .saml_config_options import SamlConfigOptions, SamlConfigOptionsDict


class CreateSecurityConfigRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of security configuration."""

    name: str
    """The name of the security configuration."""

    description: Optional[str] = UNSET
    """A description of the security configuration."""

    saml_options: Optional[SamlConfigOptions] = Field(default=UNSET, alias="samlOptions")
    iam_identity_center_options: Optional[CreateIamIdentityCenterConfigOptions] = Field(
        default=UNSET, alias="iamIdentityCenterOptions"
    )
    iam_federation_options: Optional[IamFederationConfigOptions] = Field(default=UNSET, alias="iamFederationOptions")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class CreateSecurityConfigRequestDict(TypedDict):
    type_: str
    name: str
    description: NotRequired[str]
    saml_options: NotRequired[SamlConfigOptionsDict]
    iam_identity_center_options: NotRequired[CreateIamIdentityCenterConfigOptionsDict]
    iam_federation_options: NotRequired[IamFederationConfigOptionsDict]
    client_token: NotRequired[str]
