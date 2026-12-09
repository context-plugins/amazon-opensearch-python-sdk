from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteSecurityConfigRequest(SdkBaseModel):
    id: str
    """The security configuration identifier. For SAML the ID will be saml/&lt;accountId&gt;/&lt;idpProviderName&gt;.
    For example, saml/123456789123/OKTADev."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class DeleteSecurityConfigRequestDict(TypedDict):
    id: str
    client_token: NotRequired[str]
