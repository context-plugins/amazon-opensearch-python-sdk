from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .authorized_principal import AuthorizedPrincipal, AuthorizedPrincipalDict


class ListVpcEndpointAccessResponse(SdkBaseModel):
    authorized_principal_list: list[AuthorizedPrincipal] = Field(alias="AuthorizedPrincipalList")
    """A list of IAM principals that can currently access the domain."""

    next_token: str = Field(alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class ListVpcEndpointAccessResponseDict(TypedDict):
    authorized_principal_list: list[AuthorizedPrincipalDict]
    next_token: str
