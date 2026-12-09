from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EsDomainAuthorizeVpcEndpointAccess201511Request(SdkBaseModel):
    account: str = Field(alias="Account")
    """The account ID to grant access to."""


class EsDomainAuthorizeVpcEndpointAccess201511RequestDict(TypedDict):
    account: str
