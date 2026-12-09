from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamFederationOptionsOutput(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether IAM identity federation is currently enabled for the domain."""

    subject_key: Optional[str] = Field(default=UNSET, alias="SubjectKey")
    """The configured key in the SAML assertion for the user's subject identifier."""

    roles_key: Optional[str] = Field(default=UNSET, alias="RolesKey")
    """The configured key in the SAML assertion for the user's role information."""


class IamFederationOptionsOutputDict(TypedDict):
    enabled: NotRequired[bool]
    subject_key: NotRequired[str]
    roles_key: NotRequired[str]
