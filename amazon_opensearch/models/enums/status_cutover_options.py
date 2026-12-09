from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCutoverOptions(str, Enum):
    """The status of the cutover."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"

    __str__ = str.__str__


StatusCutoverOptionsOrStr: TypeAlias = Annotated[StatusCutoverOptions | str, open_enum_validator(StatusCutoverOptions)]
