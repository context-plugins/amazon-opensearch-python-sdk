from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDataSourceAttachmentSummary(str, Enum):
    """The current status of the data source attachment. Valid values are PENDING, ATTACHED, and FAILED."""

    PENDING = "PENDING"
    ATTACHED = "ATTACHED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusDataSourceAttachmentSummaryOrStr: TypeAlias = Annotated[
    StatusDataSourceAttachmentSummary | str, open_enum_validator(StatusDataSourceAttachmentSummary)
]
