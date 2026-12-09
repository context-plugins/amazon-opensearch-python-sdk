from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScheduledBy(str, Enum):
    """Whether the action was scheduled manually (CUSTOMER, or by OpenSearch Service automatically (SYSTEM)."""

    CUSTOMER = "CUSTOMER"
    SYSTEM = "SYSTEM"

    __str__ = str.__str__


ScheduledByOrStr: TypeAlias = Annotated[ScheduledBy | str, open_enum_validator(ScheduledBy)]
