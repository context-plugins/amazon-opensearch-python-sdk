from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VolumeType(str, Enum):
    """Specifies the type of EBS volumes attached to data nodes."""

    STANDARD = "standard"
    GP2 = "gp2"
    IO1 = "io1"
    GP3 = "gp3"

    __str__ = str.__str__


VolumeTypeOrStr: TypeAlias = Annotated[VolumeType | str, open_enum_validator(VolumeType)]
