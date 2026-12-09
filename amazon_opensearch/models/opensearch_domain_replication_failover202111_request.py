from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchDomainReplicationFailover202111Request(SdkBaseModel):
    peer_domain_arn: str = Field(alias="PeerDomainArn")
    """The Amazon Resource Name (ARN) of the relationship's current primary. The request is rejected if this domain is
    no longer the peer of the domain you are calling."""

    allow_data_loss: bool = Field(alias="AllowDataLoss")
    """Acknowledges that writes which had not yet replicated are lost. You must set this to true; the request is
    rejected otherwise."""


class OpensearchDomainReplicationFailover202111RequestDict(TypedDict):
    peer_domain_arn: str
    allow_data_loss: bool
