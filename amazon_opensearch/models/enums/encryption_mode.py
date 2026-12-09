from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionMode(str, Enum):
    """The type of encryption at rest applied to the domain's data. Valid values are DISK and NATIVE. DISK is the
    default and uses volume-level encryption. NATIVE uses engine-native, index-level encryption and requires encryption
    at rest to be enabled and OpenSearch version 3.3 or later. After the mode is set to NATIVE, it can't be changed back
    to DISK."""

    DISK = "DISK"
    NATIVE = "NATIVE"

    __str__ = str.__str__


EncryptionModeOrStr: TypeAlias = Annotated[EncryptionMode | str, open_enum_validator(EncryptionMode)]
