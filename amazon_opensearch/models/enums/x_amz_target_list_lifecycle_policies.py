from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLifecyclePolicies(str, Enum):
    OPEN_SEARCH_SERVERLESS_LIST_LIFECYCLE_POLICIES = "OpenSearchServerless.ListLifecyclePolicies"

    __str__ = str.__str__


XAmzTargetListLifecyclePoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetListLifecyclePolicies | str, open_enum_validator(XAmzTargetListLifecyclePolicies)
]
