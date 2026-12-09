from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantTdukch(str, Enum):
    """The current status of the capability. Possible values: creating, create_failed, active, updating, update_failed,
    deleting, delete_failed."""

    CREATING = "creating"
    CREATE_FAILED = "create_failed"
    ACTIVE = "active"
    UPDATING = "updating"
    UPDATE_FAILED = "update_failed"
    DELETING = "deleting"
    DELETE_FAILED = "delete_failed"

    __str__ = str.__str__


StatusVariantTdukchOrStr: TypeAlias = Annotated[StatusVariantTdukch | str, open_enum_validator(StatusVariantTdukch)]
