from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSecurityPolicy(str, Enum):
    OPEN_SEARCH_SERVERLESS_GET_SECURITY_POLICY = "OpenSearchServerless.GetSecurityPolicy"

    __str__ = str.__str__


XAmzTargetGetSecurityPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetSecurityPolicy | str, open_enum_validator(XAmzTargetGetSecurityPolicy)
]
