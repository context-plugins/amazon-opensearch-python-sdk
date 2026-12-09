from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteIndex(str, Enum):
    OPEN_SEARCH_SERVERLESS_DELETE_INDEX = "OpenSearchServerless.DeleteIndex"

    __str__ = str.__str__


XAmzTargetDeleteIndexOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteIndex | str, open_enum_validator(XAmzTargetDeleteIndex)
]
