from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WarmType(str, Enum):
    """The instance type for the cluster's warm nodes."""

    ULTRAWARM1_MEDIUM_SEARCH = "ultrawarm1.medium.search"
    ULTRAWARM1_LARGE_SEARCH = "ultrawarm1.large.search"
    ULTRAWARM1_XLARGE_SEARCH = "ultrawarm1.xlarge.search"

    __str__ = str.__str__


WarmTypeOrStr: TypeAlias = Annotated[WarmType | str, open_enum_validator(WarmType)]
