from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInsight(str, Enum):
    """The current status of the insight. Possible values are ACTIVE, RESOLVED, and DISMISSED."""

    ACTIVE = "ACTIVE"
    RESOLVED = "RESOLVED"
    DISMISSED = "DISMISSED"

    __str__ = str.__str__


StatusInsightOrStr: TypeAlias = Annotated[StatusInsight | str, open_enum_validator(StatusInsight)]
