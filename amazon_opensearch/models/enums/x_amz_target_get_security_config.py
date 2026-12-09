from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSecurityConfig(str, Enum):
    OPEN_SEARCH_SERVERLESS_GET_SECURITY_CONFIG = "OpenSearchServerless.GetSecurityConfig"

    __str__ = str.__str__


XAmzTargetGetSecurityConfigOrStr: TypeAlias = Annotated[
    XAmzTargetGetSecurityConfig | str, open_enum_validator(XAmzTargetGetSecurityConfig)
]
