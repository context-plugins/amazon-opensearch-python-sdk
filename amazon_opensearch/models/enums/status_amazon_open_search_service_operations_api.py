from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonOpenSearchServiceOperationsApi(str, Enum):
    """The status of the data source attachment. Valid values are PENDING (waiting for resources to become active),
    ATTACHED (successfully attached), and FAILED (attachment timed out or encountered a non-retryable error)."""

    PENDING = "PENDING"
    ATTACHED = "ATTACHED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonOpenSearchServiceOperationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonOpenSearchServiceOperationsApi | str, open_enum_validator(StatusAmazonOpenSearchServiceOperationsApi)
]
