from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpensearchDomainReplicationAddPeer202111Request(SdkBaseModel):
    peer_domain_arn: str = Field(alias="PeerDomainArn")
    """The Amazon Resource Name (ARN) of the domain to replicate to. The peer must be in a different Region from the
    domain you are calling, and in the same AWS account."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """When true, validates the request and reports whether replication could be established, without changing either
    domain."""


class OpensearchDomainReplicationAddPeer202111RequestDict(TypedDict):
    peer_domain_arn: str
    dry_run: NotRequired[bool]
