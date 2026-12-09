from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JwtOptionsInput(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True to enable JWT authentication and authorization for a domain."""

    subject_key: Optional[str] = Field(default=UNSET, alias="SubjectKey")
    """Element of the JWT assertion to use for the user name."""

    roles_key: Optional[str] = Field(default=UNSET, alias="RolesKey")
    """Element of the JWT assertion to use for roles."""

    jwks_url: Optional[str] = Field(default=UNSET, alias="JwksUrl")
    """The URL endpoint that hosts the JSON Web Key Set (JWKS) containing public keys used to verify JWT signatures."""

    public_key: Optional[str] = Field(default=UNSET, alias="PublicKey")
    """Element of the JWT assertion used by the cluster to verify JWT signatures."""


class JwtOptionsInputDict(TypedDict):
    enabled: NotRequired[bool]
    subject_key: NotRequired[str]
    roles_key: NotRequired[str]
    jwks_url: NotRequired[str]
    public_key: NotRequired[str]
