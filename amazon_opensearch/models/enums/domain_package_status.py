from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainPackageStatus(str, Enum):
    """State of the association."""

    ASSOCIATING = "ASSOCIATING"
    ASSOCIATION_FAILED = "ASSOCIATION_FAILED"
    ACTIVE = "ACTIVE"
    DISSOCIATING = "DISSOCIATING"
    DISSOCIATION_FAILED = "DISSOCIATION_FAILED"

    __str__ = str.__str__


DomainPackageStatusOrStr: TypeAlias = Annotated[DomainPackageStatus | str, open_enum_validator(DomainPackageStatus)]
