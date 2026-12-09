from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonOpenSearchServiceReplicationApi(str, Enum):
    """The state of the replication relationship. This is PENDING_SETUP immediately after the request is accepted."""

    PENDING_SETUP = "PENDING_SETUP"
    ACTIVE = "ACTIVE"
    SWITCHING_OVER = "SWITCHING_OVER"
    FAILING_OVER = "FAILING_OVER"
    PENDING_REMOVAL = "PENDING_REMOVAL"
    DETACHED = "DETACHED"
    EJECTED = "EJECTED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonOpenSearchServiceReplicationApiOrStr: TypeAlias = Annotated[
    StatusAmazonOpenSearchServiceReplicationApi | str, open_enum_validator(StatusAmazonOpenSearchServiceReplicationApi)
]
