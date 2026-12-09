from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NodeStatus(str, Enum):
    """Indicates if the node is active or in standby."""

    ACTIVE = "Active"
    STAND_BY = "StandBy"
    NOT_AVAILABLE = "NotAvailable"

    __str__ = str.__str__


NodeStatusOrStr: TypeAlias = Annotated[NodeStatus | str, open_enum_validator(NodeStatus)]
