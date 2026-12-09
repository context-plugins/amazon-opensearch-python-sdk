from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsDomainInformation(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the domain owner."""

    domain_name: str = Field(alias="DomainName")
    """Name of the domain."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region in which the domain is located."""


class AwsDomainInformationDict(TypedDict):
    owner_id: NotRequired[str]
    domain_name: str
    region: NotRequired[str]
