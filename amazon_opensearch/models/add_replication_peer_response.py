from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_open_search_service_replication_api import StatusAmazonOpenSearchServiceReplicationApiOrStr


class AddReplicationPeerResponse(SdkBaseModel):
    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainArn")
    """The Amazon Resource Name (ARN) of the domain that is now replicating to the peer."""

    status: Optional[StatusAmazonOpenSearchServiceReplicationApiOrStr] = Field(default=UNSET, alias="Status")
    """The state of the replication relationship. This is PENDING_SETUP immediately after the request is accepted."""


class AddReplicationPeerResponseDict(TypedDict):
    domain_arn: NotRequired[str]
    status: NotRequired[StatusAmazonOpenSearchServiceReplicationApiOrStr]
