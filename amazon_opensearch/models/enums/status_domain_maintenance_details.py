from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDomainMaintenanceDetails(str, Enum):
    """The status of the action."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusDomainMaintenanceDetailsOrStr: TypeAlias = Annotated[
    StatusDomainMaintenanceDetails | str, open_enum_validator(StatusDomainMaintenanceDetails)
]
