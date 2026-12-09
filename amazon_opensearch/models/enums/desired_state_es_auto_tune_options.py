from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DesiredStateEsAutoTuneOptions(str, Enum):
    """Specifies the Auto-Tune desired state. Valid values are ENABLED, DISABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DesiredStateEsAutoTuneOptionsOrStr: TypeAlias = Annotated[
    DesiredStateEsAutoTuneOptions | str, open_enum_validator(DesiredStateEsAutoTuneOptions)
]
