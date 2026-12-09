from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .es_authorized_principal import EsAuthorizedPrincipal, EsAuthorizedPrincipalDict


class EsListVpcEndpointAccessResponse(SdkBaseModel):
    authorized_principal_list: list[EsAuthorizedPrincipal] = Field(alias="AuthorizedPrincipalList")
    """List of AuthorizedPrincipal describing the details of the permissions to manage VPC endpoints against the
    specified domain."""

    next_token: str = Field(alias="NextToken")
    """Provides an identifier to allow retrieval of paginated results."""


class EsListVpcEndpointAccessResponseDict(TypedDict):
    authorized_principal_list: list[EsAuthorizedPrincipalDict]
    next_token: str
