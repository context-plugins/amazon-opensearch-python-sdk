from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RollbackOnDisableEsAutoTuneOptions(str, Enum):
    """Specifies the rollback state while disabling Auto-Tune for the domain. Valid values are NO_ROLLBACK,
    DEFAULT_ROLLBACK."""

    NO_ROLLBACK = "NO_ROLLBACK"
    DEFAULT_ROLLBACK = "DEFAULT_ROLLBACK"

    __str__ = str.__str__


RollbackOnDisableEsAutoTuneOptionsOrStr: TypeAlias = Annotated[
    RollbackOnDisableEsAutoTuneOptions | str, open_enum_validator(RollbackOnDisableEsAutoTuneOptions)
]
