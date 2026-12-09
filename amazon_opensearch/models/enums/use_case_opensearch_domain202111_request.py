from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UseCaseOpensearchDomain202111Request(str, Enum):
    """The primary use case for the domain. For valid values, see DomainUseCase."""

    SEARCH = "SEARCH"
    VECTOR = "VECTOR"
    OBSERVABILITY = "OBSERVABILITY"
    MIXED = "MIXED"

    __str__ = str.__str__


UseCaseOpensearchDomain202111RequestOrStr: TypeAlias = Annotated[
    UseCaseOpensearchDomain202111Request | str, open_enum_validator(UseCaseOpensearchDomain202111Request)
]
