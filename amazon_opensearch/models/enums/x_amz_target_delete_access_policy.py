from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAccessPolicy(str, Enum):
    OPEN_SEARCH_SERVERLESS_DELETE_ACCESS_POLICY = "OpenSearchServerless.DeleteAccessPolicy"

    __str__ = str.__str__


XAmzTargetDeleteAccessPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAccessPolicy | str, open_enum_validator(XAmzTargetDeleteAccessPolicy)
]
