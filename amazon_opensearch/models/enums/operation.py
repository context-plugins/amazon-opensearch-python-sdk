from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Operation(str, Enum):
    """The operation that was performed on the package scope."""

    ADD = "ADD"
    OVERRIDE = "OVERRIDE"
    REMOVE = "REMOVE"

    __str__ = str.__str__


OperationOrStr: TypeAlias = Annotated[Operation | str, open_enum_validator(Operation)]
