from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoTuneType(str, Enum):
    """The type of Auto-Tune action."""

    SCHEDULED_ACTION = "SCHEDULED_ACTION"

    __str__ = str.__str__


AutoTuneTypeOrStr: TypeAlias = Annotated[AutoTuneType | str, open_enum_validator(AutoTuneType)]
