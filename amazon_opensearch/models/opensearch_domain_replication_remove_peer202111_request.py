from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchDomainReplicationRemovePeer202111Request(SdkBaseModel):
    peer_domain_arn: str = Field(alias="PeerDomainArn")
    """The Amazon Resource Name (ARN) of the peer to stop replicating with. Both domains are named so that the request
    identifies exactly one replication relationship."""


class OpensearchDomainReplicationRemovePeer202111RequestDict(TypedDict):
    peer_domain_arn: str
