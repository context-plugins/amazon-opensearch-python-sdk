from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateSecurityPolicy(str, Enum):
    OPEN_SEARCH_SERVERLESS_UPDATE_SECURITY_POLICY = "OpenSearchServerless.UpdateSecurityPolicy"

    __str__ = str.__str__


XAmzTargetUpdateSecurityPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateSecurityPolicy | str, open_enum_validator(XAmzTargetUpdateSecurityPolicy)
]
