from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_options import VpcOptions, VpcOptionsDict


class OpensearchVpcEndpoints202111Request(SdkBaseModel):
    domain_arn: str = Field(alias="DomainArn")
    """The Amazon Resource Name (ARN) of the domain to create the endpoint for."""

    vpc_options: VpcOptions = Field(alias="VpcOptions")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class OpensearchVpcEndpoints202111RequestDict(TypedDict):
    domain_arn: str
    vpc_options: VpcOptionsDict
    client_token: NotRequired[str]
