from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListDomainMaintenances(str, Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusListDomainMaintenancesOrStr: TypeAlias = Annotated[
    StatusListDomainMaintenances | str, open_enum_validator(StatusListDomainMaintenances)
]
