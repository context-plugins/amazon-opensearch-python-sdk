from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSecurityPolicies(str, Enum):
    OPEN_SEARCH_SERVERLESS_LIST_SECURITY_POLICIES = "OpenSearchServerless.ListSecurityPolicies"

    __str__ = str.__str__


XAmzTargetListSecurityPoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetListSecurityPolicies | str, open_enum_validator(XAmzTargetListSecurityPolicies)
]
