from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamFederationOptionsInput(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies whether IAM identity federation is enabled for the OpenSearch domain."""

    subject_key: Optional[str] = Field(default=UNSET, alias="SubjectKey")
    """The key in the SAML assertion that contains the user's subject identifier."""

    roles_key: Optional[str] = Field(default=UNSET, alias="RolesKey")
    """The key in the SAML assertion that contains the user's role information."""


class IamFederationOptionsInputDict(TypedDict):
    enabled: NotRequired[bool]
    subject_key: NotRequired[str]
    roles_key: NotRequired[str]
