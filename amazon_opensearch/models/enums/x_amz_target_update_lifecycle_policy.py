from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLifecyclePolicy(str, Enum):
    OPEN_SEARCH_SERVERLESS_UPDATE_LIFECYCLE_POLICY = "OpenSearchServerless.UpdateLifecyclePolicy"

    __str__ = str.__str__


XAmzTargetUpdateLifecyclePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLifecyclePolicy | str, open_enum_validator(XAmzTargetUpdateLifecyclePolicy)
]
