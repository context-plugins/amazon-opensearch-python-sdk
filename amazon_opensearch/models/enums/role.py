from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Role(str, Enum):
    """The domain's role in the arrangement, either PRIMARY or SECONDARY. Absent when the domain is not replicating."""

    PRIMARY = "PRIMARY"
    SECONDARY = "SECONDARY"

    __str__ = str.__str__


RoleOrStr: TypeAlias = Annotated[Role | str, open_enum_validator(Role)]
