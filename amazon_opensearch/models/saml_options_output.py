from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saml_idp import SamlIdp, SamlIdpDict


class SamlOptionsOutput(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True if SAML is enabled."""

    idp: Optional[SamlIdp] = Field(default=UNSET, alias="Idp")
    subject_key: Optional[str] = Field(default=UNSET, alias="SubjectKey")
    """The key used for matching the SAML subject attribute."""

    roles_key: Optional[str] = Field(default=UNSET, alias="RolesKey")
    """The key used for matching the SAML roles attribute."""

    session_timeout_minutes: Optional[int] = Field(default=UNSET, alias="SessionTimeoutMinutes")
    """The duration, in minutes, after which a user session becomes inactive."""


class SamlOptionsOutputDict(TypedDict):
    enabled: NotRequired[bool]
    idp: NotRequired[SamlIdpDict]
    subject_key: NotRequired[str]
    roles_key: NotRequired[str]
    session_timeout_minutes: NotRequired[int]
