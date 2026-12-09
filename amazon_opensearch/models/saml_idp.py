from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SamlIdp(SdkBaseModel):
    metadata_content: str = Field(alias="MetadataContent")
    """The metadata of the SAML application, in XML format."""

    entity_id: str = Field(alias="EntityId")
    """The unique entity ID of the application in the SAML identity provider."""


class SamlIdpDict(TypedDict):
    metadata_content: str
    entity_id: str
