from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainPackageStatusEsDomainPackageDetails(str, Enum):
    """State of the association. Values are ASSOCIATING/ASSOCIATION_FAILED/ACTIVE/DISSOCIATING/DISSOCIATION_FAILED."""

    ASSOCIATING = "ASSOCIATING"
    ASSOCIATION_FAILED = "ASSOCIATION_FAILED"
    ACTIVE = "ACTIVE"
    DISSOCIATING = "DISSOCIATING"
    DISSOCIATION_FAILED = "DISSOCIATION_FAILED"

    __str__ = str.__str__


DomainPackageStatusEsDomainPackageDetailsOrStr: TypeAlias = Annotated[
    DomainPackageStatusEsDomainPackageDetails | str, open_enum_validator(DomainPackageStatusEsDomainPackageDetails)
]
