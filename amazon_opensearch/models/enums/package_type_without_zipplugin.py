from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PackageTypeWithoutZipplugin(str, Enum):
    """Currently supports only TXT-DICTIONARY."""

    TXT_DICTIONARY = "TXT-DICTIONARY"

    __str__ = str.__str__


PackageTypeWithoutZippluginOrStr: TypeAlias = Annotated[
    PackageTypeWithoutZipplugin | str, open_enum_validator(PackageTypeWithoutZipplugin)
]
