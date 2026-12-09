from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The status of the deregistration operation. Returns deleting when the capability is being removed."""

    CREATING = "creating"
    CREATE_FAILED = "create_failed"
    ACTIVE = "active"
    UPDATING = "updating"
    UPDATE_FAILED = "update_failed"
    DELETING = "deleting"
    DELETE_FAILED = "delete_failed"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
