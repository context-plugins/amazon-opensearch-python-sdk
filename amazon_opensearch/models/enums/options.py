from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Options(str, Enum):
    """The IP address options for the domain."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"

    __str__ = str.__str__


OptionsOrStr: TypeAlias = Annotated[Options | str, open_enum_validator(Options)]
