from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """The action that the service takes."""

    AUTOMATIC_CUTOVER_TO_PRIMARY_CLUSTER = "AutomaticCutoverToPrimaryCluster"
    DELETE_PRIMARY_CLUSTER = "DeletePrimaryCluster"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
