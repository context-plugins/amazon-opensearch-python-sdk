from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PackageType(str, Enum):
    """The type of package."""

    TXT_DICTIONARY = "TXT-DICTIONARY"
    ZIP_PLUGIN = "ZIP-PLUGIN"
    PACKAGE_LICENSE = "PACKAGE-LICENSE"
    PACKAGE_CONFIG = "PACKAGE-CONFIG"

    __str__ = str.__str__


PackageTypeOrStr: TypeAlias = Annotated[PackageType | str, open_enum_validator(PackageType)]
