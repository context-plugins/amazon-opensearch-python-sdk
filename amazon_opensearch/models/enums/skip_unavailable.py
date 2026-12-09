from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SkipUnavailable(str, Enum):
    """The status of the SkipUnavailable setting for the outbound connection. This feature allows you to specify some
    clusters as optional and ensure that your cross-cluster queries return partial results despite failures on one or
    more remote clusters."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


SkipUnavailableOrStr: TypeAlias = Annotated[SkipUnavailable | str, open_enum_validator(SkipUnavailable)]
