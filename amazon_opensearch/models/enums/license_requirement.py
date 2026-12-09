from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LicenseRequirement(str, Enum):
    """The license requirements for the package."""

    REQUIRED = "REQUIRED"
    OPTIONAL = "OPTIONAL"
    NONE = "NONE"

    __str__ = str.__str__


LicenseRequirementOrStr: TypeAlias = Annotated[LicenseRequirement | str, open_enum_validator(LicenseRequirement)]
