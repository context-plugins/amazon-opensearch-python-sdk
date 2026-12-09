from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameEsDescribePackagesFilter(str, Enum):
    """Any field from PackageDetails."""

    PACKAGE_ID = "PackageID"
    PACKAGE_NAME = "PackageName"
    PACKAGE_STATUS = "PackageStatus"

    __str__ = str.__str__


NameEsDescribePackagesFilterOrStr: TypeAlias = Annotated[
    NameEsDescribePackagesFilter | str, open_enum_validator(NameEsDescribePackagesFilter)
]
