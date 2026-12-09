from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Target(str, Enum):
    """The cluster that the domain is cutting over to."""

    CLONED_CLUSTER = "ClonedCluster"
    PRIMARY_CLUSTER = "PrimaryCluster"

    __str__ = str.__str__


TargetOrStr: TypeAlias = Annotated[Target | str, open_enum_validator(Target)]
