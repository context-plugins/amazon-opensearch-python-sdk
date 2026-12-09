from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SamlConfigOptions(SdkBaseModel):
    metadata: str
    """The XML IdP metadata file generated from your identity provider."""

    user_attribute: Optional[str] = Field(default=UNSET, alias="userAttribute")
    """A user attribute for this SAML integration."""

    group_attribute: Optional[str] = Field(default=UNSET, alias="groupAttribute")
    """The group attribute for this SAML integration."""

    open_search_serverless_entity_id: Optional[str] = Field(default=UNSET, alias="openSearchServerlessEntityId")
    """Custom entity ID attribute to override the default entity ID for this SAML integration."""

    session_timeout: Optional[int] = Field(default=UNSET, alias="sessionTimeout")
    """The session timeout, in minutes. Default is 60 minutes (12 hours)."""


class SamlConfigOptionsDict(TypedDict):
    metadata: str
    user_attribute: NotRequired[str]
    group_attribute: NotRequired[str]
    open_search_serverless_entity_id: NotRequired[str]
    session_timeout: NotRequired[int]
