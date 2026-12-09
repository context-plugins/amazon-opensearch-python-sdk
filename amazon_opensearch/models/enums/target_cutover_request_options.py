from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetCutoverRequestOptions(str, Enum):
    """The cluster to cut over to. ClonedCluster makes the cloned cluster serve the domain. PrimaryCluster keeps the
    primary cluster and ends the upgrade."""

    CLONED_CLUSTER = "ClonedCluster"
    PRIMARY_CLUSTER = "PrimaryCluster"

    __str__ = str.__str__


TargetCutoverRequestOptionsOrStr: TypeAlias = Annotated[
    TargetCutoverRequestOptions | str, open_enum_validator(TargetCutoverRequestOptions)
]
