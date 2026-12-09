from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_failover_replication_response import StatusFailoverReplicationResponseOrStr


class FailoverReplicationResponse(SdkBaseModel):
    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainArn")
    """The Amazon Resource Name (ARN) of the domain being promoted."""

    status: Optional[StatusFailoverReplicationResponseOrStr] = Field(default=UNSET, alias="Status")
    """The state of the replication relationship. This is FAILING_OVER while the promotion is in progress."""


class FailoverReplicationResponseDict(TypedDict):
    domain_arn: NotRequired[str]
    status: NotRequired[StatusFailoverReplicationResponseOrStr]
