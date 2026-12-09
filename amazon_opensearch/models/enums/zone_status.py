from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ZoneStatus(str, Enum):
    """The current state of the Availability Zone. Current options are Active and StandBy. Active - Data nodes in the
    Availability Zone are in use. StandBy - Data nodes in the Availability Zone are in a standby state. NotAvailable -
    Unable to retrieve information."""

    ACTIVE = "Active"
    STAND_BY = "StandBy"
    NOT_AVAILABLE = "NotAvailable"

    __str__ = str.__str__


ZoneStatusOrStr: TypeAlias = Annotated[ZoneStatus | str, open_enum_validator(ZoneStatus)]
