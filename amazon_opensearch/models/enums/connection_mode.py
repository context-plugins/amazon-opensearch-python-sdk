from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionMode(str, Enum):
    """The connection mode."""

    DIRECT = "DIRECT"
    VPC_ENDPOINT = "VPC_ENDPOINT"

    __str__ = str.__str__


ConnectionModeOrStr: TypeAlias = Annotated[ConnectionMode | str, open_enum_validator(ConnectionMode)]
