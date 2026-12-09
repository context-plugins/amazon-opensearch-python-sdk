from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DesiredStateAutoTuneOptions(str, Enum):
    """Whether Auto-Tune is enabled or disabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DesiredStateAutoTuneOptionsOrStr: TypeAlias = Annotated[
    DesiredStateAutoTuneOptions | str, open_enum_validator(DesiredStateAutoTuneOptions)
]
