from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DesiredState(str, Enum):
    """The desired state of the natural language query generation feature. Valid values are ENABLED and DISABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DesiredStateOrStr: TypeAlias = Annotated[DesiredState | str, open_enum_validator(DesiredState)]
