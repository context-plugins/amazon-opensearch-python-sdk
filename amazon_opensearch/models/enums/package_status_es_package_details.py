from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PackageStatusEsPackageDetails(str, Enum):
    """Current state of the package. Values are COPYING/COPY_FAILED/AVAILABLE/DELETING/DELETE_FAILED"""

    COPYING = "COPYING"
    COPY_FAILED = "COPY_FAILED"
    VALIDATING = "VALIDATING"
    VALIDATION_FAILED = "VALIDATION_FAILED"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    DELETED = "DELETED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


PackageStatusEsPackageDetailsOrStr: TypeAlias = Annotated[
    PackageStatusEsPackageDetails | str, open_enum_validator(PackageStatusEsPackageDetails)
]
