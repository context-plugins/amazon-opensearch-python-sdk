from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalType(str, Enum):
    """The type of principal."""

    AWS_ACCOUNT = "AWS_ACCOUNT"
    AWS_SERVICE = "AWS_SERVICE"

    __str__ = str.__str__


PrincipalTypeOrStr: TypeAlias = Annotated[PrincipalType | str, open_enum_validator(PrincipalType)]
