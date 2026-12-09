from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListApplications(str, Enum):
    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusListApplicationsOrStr: TypeAlias = Annotated[
    StatusListApplications | str, open_enum_validator(StatusListApplications)
]
