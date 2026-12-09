from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeverityScheduledAction(str, Enum):
    """The severity of the action."""

    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"

    __str__ = str.__str__


SeverityScheduledActionOrStr: TypeAlias = Annotated[
    SeverityScheduledAction | str, open_enum_validator(SeverityScheduledAction)
]
