from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionType(str, Enum):
    """The type of Auto-Tune action."""

    JVM_HEAP_SIZE_TUNING = "JVM_HEAP_SIZE_TUNING"
    JVM_YOUNG_GEN_TUNING = "JVM_YOUNG_GEN_TUNING"

    __str__ = str.__str__


ActionTypeOrStr: TypeAlias = Annotated[ActionType | str, open_enum_validator(ActionType)]
