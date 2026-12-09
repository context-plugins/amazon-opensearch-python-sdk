from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PackageTypeEsDomainPackageDetails(str, Enum):
    """Currently supports only TXT-DICTIONARY."""

    TXT_DICTIONARY = "TXT-DICTIONARY"

    __str__ = str.__str__


PackageTypeEsDomainPackageDetailsOrStr: TypeAlias = Annotated[
    PackageTypeEsDomainPackageDetails | str, open_enum_validator(PackageTypeEsDomainPackageDetails)
]
