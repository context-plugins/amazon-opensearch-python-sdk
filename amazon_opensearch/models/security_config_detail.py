from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_federation_config_options import IamFederationConfigOptions, IamFederationConfigOptionsDict
from .iam_identity_center_config_options import IamIdentityCenterConfigOptions, IamIdentityCenterConfigOptionsDict
from .saml_config_options import SamlConfigOptions, SamlConfigOptionsDict


class SecurityConfigDetail(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the security configuration."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of security configuration."""

    config_version: Optional[str] = Field(default=UNSET, alias="configVersion")
    """The version of the security configuration."""

    description: Optional[str] = UNSET
    """The description of the security configuration."""

    saml_options: Optional[SamlConfigOptions] = Field(default=UNSET, alias="samlOptions")
    iam_identity_center_options: Optional[IamIdentityCenterConfigOptions] = Field(
        default=UNSET, alias="iamIdentityCenterOptions"
    )
    iam_federation_options: Optional[IamFederationConfigOptions] = Field(default=UNSET, alias="iamFederationOptions")
    created_date: Optional[int] = Field(default=UNSET, alias="createdDate")
    """The date the configuration was created."""

    last_modified_date: Optional[int] = Field(default=UNSET, alias="lastModifiedDate")
    """The timestamp of when the configuration was last modified."""


class SecurityConfigDetailDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    config_version: NotRequired[str]
    description: NotRequired[str]
    saml_options: NotRequired[SamlConfigOptionsDict]
    iam_identity_center_options: NotRequired[IamIdentityCenterConfigOptionsDict]
    iam_federation_options: NotRequired[IamFederationConfigOptionsDict]
    created_date: NotRequired[int]
    last_modified_date: NotRequired[int]
