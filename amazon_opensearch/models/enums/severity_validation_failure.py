from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeverityValidationFailure(str, Enum):
    """The severity of the validation failure."""

    CRITICAL = "Critical"
    WARNING = "Warning"

    __str__ = str.__str__


SeverityValidationFailureOrStr: TypeAlias = Annotated[
    SeverityValidationFailure | str, open_enum_validator(SeverityValidationFailure)
]
