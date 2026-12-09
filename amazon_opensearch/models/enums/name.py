from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Name(str, Enum):
    """Any field from PackageDetails."""

    PACKAGE_ID = "PackageID"
    PACKAGE_NAME = "PackageName"
    PACKAGE_STATUS = "PackageStatus"
    PACKAGE_TYPE = "PackageType"
    ENGINE_VERSION = "EngineVersion"
    PACKAGE_OWNER = "PackageOwner"

    __str__ = str.__str__


NameOrStr: TypeAlias = Annotated[Name | str, open_enum_validator(Name)]
