from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JwtOptionsOutput(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True if JWT use is enabled."""

    subject_key: Optional[str] = Field(default=UNSET, alias="SubjectKey")
    """The key used for matching the JWT subject attribute."""

    roles_key: Optional[str] = Field(default=UNSET, alias="RolesKey")
    """The key used for matching the JWT roles attribute."""

    jwks_url: Optional[str] = Field(default=UNSET, alias="JwksUrl")
    """The configured JWKS URL endpoint from which the cluster retrieves public keys to verify JWT requests."""

    public_key: Optional[str] = Field(default=UNSET, alias="PublicKey")
    """The key used to verify the signature of incoming JWT requests."""


class JwtOptionsOutputDict(TypedDict):
    enabled: NotRequired[bool]
    subject_key: NotRequired[str]
    roles_key: NotRequired[str]
    jwks_url: NotRequired[str]
    public_key: NotRequired[str]
