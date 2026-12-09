from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeScheduledAction(str, Enum):
    """The type of action that will be taken on the domain."""

    SERVICE_SOFTWARE_UPDATE = "SERVICE_SOFTWARE_UPDATE"
    JVM_HEAP_SIZE_TUNING = "JVM_HEAP_SIZE_TUNING"
    JVM_YOUNG_GEN_TUNING = "JVM_YOUNG_GEN_TUNING"

    __str__ = str.__str__


TypeScheduledActionOrStr: TypeAlias = Annotated[TypeScheduledAction | str, open_enum_validator(TypeScheduledAction)]
