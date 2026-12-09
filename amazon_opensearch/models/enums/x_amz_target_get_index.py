from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetIndex(str, Enum):
    OPEN_SEARCH_SERVERLESS_GET_INDEX = "OpenSearchServerless.GetIndex"

    __str__ = str.__str__


XAmzTargetGetIndexOrStr: TypeAlias = Annotated[XAmzTargetGetIndex | str, open_enum_validator(XAmzTargetGetIndex)]
