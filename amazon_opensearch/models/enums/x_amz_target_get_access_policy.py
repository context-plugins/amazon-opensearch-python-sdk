from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAccessPolicy(str, Enum):
    OPEN_SEARCH_SERVERLESS_GET_ACCESS_POLICY = "OpenSearchServerless.GetAccessPolicy"

    __str__ = str.__str__


XAmzTargetGetAccessPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetAccessPolicy | str, open_enum_validator(XAmzTargetGetAccessPolicy)
]
