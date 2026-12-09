from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NodeType(str, Enum):
    """Defines the type of node, such as coordinating nodes."""

    COORDINATOR = "coordinator"

    __str__ = str.__str__


NodeTypeOrStr: TypeAlias = Annotated[NodeType | str, open_enum_validator(NodeType)]
