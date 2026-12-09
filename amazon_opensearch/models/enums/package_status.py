from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PackageStatus(str, Enum):
    """The current status of the package. The available options are AVAILABLE, COPYING, COPY_FAILED, VALIDATNG,
    VALIDATION_FAILED, DELETING, and DELETE_FAILED."""

    COPYING = "COPYING"
    COPY_FAILED = "COPY_FAILED"
    VALIDATING = "VALIDATING"
    VALIDATION_FAILED = "VALIDATION_FAILED"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    DELETED = "DELETED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


PackageStatusOrStr: TypeAlias = Annotated[PackageStatus | str, open_enum_validator(PackageStatus)]
