from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteSecurityPolicy(str, Enum):
    OPEN_SEARCH_SERVERLESS_DELETE_SECURITY_POLICY = "OpenSearchServerless.DeleteSecurityPolicy"

    __str__ = str.__str__


XAmzTargetDeleteSecurityPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteSecurityPolicy | str, open_enum_validator(XAmzTargetDeleteSecurityPolicy)
]
