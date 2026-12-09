from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    OPEN_SEARCH_SERVERLESS_CREATE_ACCESS_POLICY = "OpenSearchServerless.CreateAccessPolicy"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
