from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigChangeStatus(str, Enum):
    """The current status of the configuration change."""

    PENDING = "Pending"
    INITIALIZING = "Initializing"
    VALIDATING = "Validating"
    VALIDATION_FAILED = "ValidationFailed"
    APPLYING_CHANGES = "ApplyingChanges"
    COMPLETED = "Completed"
    PENDING_USER_INPUT = "PendingUserInput"
    CANCELLED = "Cancelled"

    __str__ = str.__str__


ConfigChangeStatusOrStr: TypeAlias = Annotated[ConfigChangeStatus | str, open_enum_validator(ConfigChangeStatus)]
