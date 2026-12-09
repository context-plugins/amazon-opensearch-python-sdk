from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EsDomainRevokeVpcEndpointAccess201511Request(SdkBaseModel):
    account: str = Field(alias="Account")
    """The account ID to revoke access from."""


class EsDomainRevokeVpcEndpointAccess201511RequestDict(TypedDict):
    account: str
