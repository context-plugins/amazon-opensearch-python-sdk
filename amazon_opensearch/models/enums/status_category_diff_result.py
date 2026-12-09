from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCategoryDiffResult(str, Enum):
    """Whether the category was compared successfully. compared means the result is complete; error means the category
    could not be read."""

    COMPARED = "compared"
    ERROR = "error"

    __str__ = str.__str__


StatusCategoryDiffResultOrStr: TypeAlias = Annotated[
    StatusCategoryDiffResult | str, open_enum_validator(StatusCategoryDiffResult)
]
