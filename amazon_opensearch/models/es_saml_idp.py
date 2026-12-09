from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EsSamlIdp(SdkBaseModel):
    metadata_content: str = Field(alias="MetadataContent")
    """The Metadata of the SAML application in xml format."""

    entity_id: str = Field(alias="EntityId")
    """The unique Entity ID of the application in SAML Identity Provider."""


class EsSamlIdpDict(TypedDict):
    metadata_content: str
    entity_id: str
