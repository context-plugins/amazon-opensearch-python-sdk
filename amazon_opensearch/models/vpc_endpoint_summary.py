from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_creating import StatusCreatingOrStr


class VpcEndpointSummary(SdkBaseModel):
    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The unique identifier of the endpoint."""

    vpc_endpoint_owner: Optional[str] = Field(default=UNSET, alias="VpcEndpointOwner")
    """The creator of the endpoint."""

    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainArn")
    """The Amazon Resource Name (ARN) of the domain associated with the endpoint."""

    status: Optional[StatusCreatingOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the endpoint."""


class VpcEndpointSummaryDict(TypedDict):
    vpc_endpoint_id: NotRequired[str]
    vpc_endpoint_owner: NotRequired[str]
    domain_arn: NotRequired[str]
    status: NotRequired[StatusCreatingOrStr]
