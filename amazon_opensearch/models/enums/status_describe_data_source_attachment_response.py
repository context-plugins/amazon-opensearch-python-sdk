from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeDataSourceAttachmentResponse(str, Enum):
    """The status of the data source attachment. Valid values are PENDING, ATTACHED, and FAILED."""

    PENDING = "PENDING"
    ATTACHED = "ATTACHED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusDescribeDataSourceAttachmentResponseOrStr: TypeAlias = Annotated[
    StatusDescribeDataSourceAttachmentResponse | str, open_enum_validator(StatusDescribeDataSourceAttachmentResponse)
]
