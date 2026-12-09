from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateStatus(str, Enum):
    """The status of your service software update. This field can take the following values: ELIGIBLE, PENDING_UPDATE,
    IN_PROGRESS, COMPLETED, and NOT_ELIGIBLE."""

    PENDING_UPDATE = "PENDING_UPDATE"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    NOT_ELIGIBLE = "NOT_ELIGIBLE"
    ELIGIBLE = "ELIGIBLE"

    __str__ = str.__str__


UpdateStatusOrStr: TypeAlias = Annotated[UpdateStatus | str, open_enum_validator(UpdateStatus)]
