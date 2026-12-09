from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteSecurityConfig(str, Enum):
    OPEN_SEARCH_SERVERLESS_DELETE_SECURITY_CONFIG = "OpenSearchServerless.DeleteSecurityConfig"

    __str__ = str.__str__


XAmzTargetDeleteSecurityConfigOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteSecurityConfig | str, open_enum_validator(XAmzTargetDeleteSecurityConfig)
]
