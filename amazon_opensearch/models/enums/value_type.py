from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueType(str, Enum):
    """The type of value that is currently being modified. Properties can have two types: PLAIN_TEXT: Contain direct
    values such as "1", "True", or "c5.large.search". STRINGIFIED_JSON: Contain content in JSON format, such as
    {"Enabled":"True"}"."""

    PLAIN_TEXT = "PLAIN_TEXT"
    STRINGIFIED_JSON = "STRINGIFIED_JSON"

    __str__ = str.__str__


ValueTypeOrStr: TypeAlias = Annotated[ValueType | str, open_enum_validator(ValueType)]
