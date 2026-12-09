from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetDomainMaintenanceStatusResponse(str, Enum):
    """The status of the maintenance action."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusGetDomainMaintenanceStatusResponseOrStr: TypeAlias = Annotated[
    StatusGetDomainMaintenanceStatusResponse | str, open_enum_validator(StatusGetDomainMaintenanceStatusResponse)
]
