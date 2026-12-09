from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageVolumeType(str, Enum):
    """If the nodes has EBS storage, indicates if the volume type is gp2 or gp3. Only applicable for data nodes."""

    STANDARD = "standard"
    GP2 = "gp2"
    IO1 = "io1"
    GP3 = "gp3"

    __str__ = str.__str__


StorageVolumeTypeOrStr: TypeAlias = Annotated[StorageVolumeType | str, open_enum_validator(StorageVolumeType)]
