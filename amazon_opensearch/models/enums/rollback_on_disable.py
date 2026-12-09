from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RollbackOnDisable(str, Enum):
    """When disabling Auto-Tune, specify NO_ROLLBACK to retain all prior Auto-Tune settings or DEFAULT_ROLLBACK to
    revert to the OpenSearch Service defaults. If you specify DEFAULT_ROLLBACK, you must include a MaintenanceSchedule
    in the request. Otherwise, OpenSearch Service is unable to perform the rollback."""

    NO_ROLLBACK = "NO_ROLLBACK"
    DEFAULT_ROLLBACK = "DEFAULT_ROLLBACK"

    __str__ = str.__str__


RollbackOnDisableOrStr: TypeAlias = Annotated[RollbackOnDisable | str, open_enum_validator(RollbackOnDisable)]
