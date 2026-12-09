from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VolumeTypeEsEbsOptions(str, Enum):
    """Specifies the volume type for EBS-based storage."""

    STANDARD = "standard"
    GP2 = "gp2"
    IO1 = "io1"
    GP3 = "gp3"

    __str__ = str.__str__


VolumeTypeEsEbsOptionsOrStr: TypeAlias = Annotated[
    VolumeTypeEsEbsOptions | str, open_enum_validator(VolumeTypeEsEbsOptions)
]
