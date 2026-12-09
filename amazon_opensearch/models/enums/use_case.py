from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UseCase(str, Enum):
    """The primary use case for the domain. For valid values, see DomainUseCase."""

    SEARCH = "SEARCH"
    VECTOR = "VECTOR"
    OBSERVABILITY = "OBSERVABILITY"
    MIXED = "MIXED"

    __str__ = str.__str__


UseCaseOrStr: TypeAlias = Annotated[UseCase | str, open_enum_validator(UseCase)]
