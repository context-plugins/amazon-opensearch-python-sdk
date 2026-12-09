from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitEsDuration(str, Enum):
    """Specifies the unit of a maintenance schedule duration. Valid value is HOURS. See the Developer Guide for more
    information."""

    HOURS = "HOURS"

    __str__ = str.__str__


UnitEsDurationOrStr: TypeAlias = Annotated[UnitEsDuration | str, open_enum_validator(UnitEsDuration)]
