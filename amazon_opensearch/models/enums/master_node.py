from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MasterNode(str, Enum):
    """Indicates whether the domain has an elected master node. Available - The domain has an elected master node.
    UnAvailable - The master node hasn't yet been elected, and a quorum to elect a new master node hasn't been
    reached."""

    AVAILABLE = "Available"
    UN_AVAILABLE = "UnAvailable"

    __str__ = str.__str__


MasterNodeOrStr: TypeAlias = Annotated[MasterNode | str, open_enum_validator(MasterNode)]
