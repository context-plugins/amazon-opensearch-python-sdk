from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLifecyclePolicy(str, Enum):
    OPEN_SEARCH_SERVERLESS_DELETE_LIFECYCLE_POLICY = "OpenSearchServerless.DeleteLifecyclePolicy"

    __str__ = str.__str__


XAmzTargetDeleteLifecyclePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLifecyclePolicy | str, open_enum_validator(XAmzTargetDeleteLifecyclePolicy)
]
