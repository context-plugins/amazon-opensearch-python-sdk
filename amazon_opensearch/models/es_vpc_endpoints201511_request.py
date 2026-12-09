from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_vpc_options import EsVpcOptions, EsVpcOptionsDict


class EsVpcEndpoints201511Request(SdkBaseModel):
    domain_arn: str = Field(alias="DomainArn")
    """The Amazon Resource Name (ARN) of the domain to grant access to."""

    vpc_options: EsVpcOptions = Field(alias="VpcOptions")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class EsVpcEndpoints201511RequestDict(TypedDict):
    domain_arn: str
    vpc_options: EsVpcOptionsDict
    client_token: NotRequired[str]
