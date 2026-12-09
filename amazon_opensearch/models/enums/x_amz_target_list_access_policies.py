from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAccessPolicies(str, Enum):
    OPEN_SEARCH_SERVERLESS_LIST_ACCESS_POLICIES = "OpenSearchServerless.ListAccessPolicies"

    __str__ = str.__str__


XAmzTargetListAccessPoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetListAccessPolicies | str, open_enum_validator(XAmzTargetListAccessPolicies)
]
