from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoTuneTypeEsAutoTune(str, Enum):
    """Specifies Auto-Tune type. Valid value is SCHEDULED_ACTION."""

    SCHEDULED_ACTION = "SCHEDULED_ACTION"

    __str__ = str.__str__


AutoTuneTypeEsAutoTuneOrStr: TypeAlias = Annotated[
    AutoTuneTypeEsAutoTune | str, open_enum_validator(AutoTuneTypeEsAutoTune)
]
