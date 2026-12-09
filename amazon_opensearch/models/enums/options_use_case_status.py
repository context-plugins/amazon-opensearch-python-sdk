from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptionsUseCaseStatus(str, Enum):
    """The use case configured for the domain."""

    SEARCH = "SEARCH"
    VECTOR = "VECTOR"
    OBSERVABILITY = "OBSERVABILITY"
    MIXED = "MIXED"

    __str__ = str.__str__


OptionsUseCaseStatusOrStr: TypeAlias = Annotated[OptionsUseCaseStatus | str, open_enum_validator(OptionsUseCaseStatus)]
