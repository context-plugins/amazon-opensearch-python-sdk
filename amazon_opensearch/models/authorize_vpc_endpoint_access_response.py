from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .authorized_principal import AuthorizedPrincipal, AuthorizedPrincipalDict


class AuthorizeVpcEndpointAccessResponse(SdkBaseModel):
    authorized_principal: AuthorizedPrincipal = Field(alias="AuthorizedPrincipal")


class AuthorizeVpcEndpointAccessResponseDict(TypedDict):
    authorized_principal: AuthorizedPrincipalDict
