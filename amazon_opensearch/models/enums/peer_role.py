from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PeerRole(str, Enum):
    """The peer's role in the relationship, either PRIMARY or SECONDARY."""

    PRIMARY = "PRIMARY"
    SECONDARY = "SECONDARY"

    __str__ = str.__str__


PeerRoleOrStr: TypeAlias = Annotated[PeerRole | str, open_enum_validator(PeerRole)]
