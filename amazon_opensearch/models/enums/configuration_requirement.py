from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigurationRequirement(str, Enum):
    """The configuration requirements for the package."""

    REQUIRED = "REQUIRED"
    OPTIONAL = "OPTIONAL"
    NONE = "NONE"

    __str__ = str.__str__


ConfigurationRequirementOrStr: TypeAlias = Annotated[
    ConfigurationRequirement | str, open_enum_validator(ConfigurationRequirement)
]
