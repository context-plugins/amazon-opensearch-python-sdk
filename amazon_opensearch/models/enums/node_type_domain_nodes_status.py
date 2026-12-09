from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NodeTypeDomainNodesStatus(str, Enum):
    """Indicates whether the nodes is a data, master, or UltraWarm node."""

    DATA = "Data"
    ULTRAWARM = "Ultrawarm"
    MASTER = "Master"
    WARM = "Warm"

    __str__ = str.__str__


NodeTypeDomainNodesStatusOrStr: TypeAlias = Annotated[
    NodeTypeDomainNodesStatus | str, open_enum_validator(NodeTypeDomainNodesStatus)
]
