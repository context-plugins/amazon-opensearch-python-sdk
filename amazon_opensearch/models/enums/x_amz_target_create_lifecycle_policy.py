from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateLifecyclePolicy(str, Enum):
    OPEN_SEARCH_SERVERLESS_CREATE_LIFECYCLE_POLICY = "OpenSearchServerless.CreateLifecyclePolicy"

    __str__ = str.__str__


XAmzTargetCreateLifecyclePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetCreateLifecyclePolicy | str, open_enum_validator(XAmzTargetCreateLifecyclePolicy)
]
