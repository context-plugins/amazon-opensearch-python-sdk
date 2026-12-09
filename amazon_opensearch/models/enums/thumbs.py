from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Thumbs(str, Enum):
    """The thumbs up or thumbs down feedback for the insight. Possible values are Up and Down."""

    UP = "Up"
    DOWN = "Down"

    __str__ = str.__str__


ThumbsOrStr: TypeAlias = Annotated[Thumbs | str, open_enum_validator(Thumbs)]
