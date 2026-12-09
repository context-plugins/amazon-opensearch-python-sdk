from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateSecurityConfig(str, Enum):
    OPEN_SEARCH_SERVERLESS_UPDATE_SECURITY_CONFIG = "OpenSearchServerless.UpdateSecurityConfig"

    __str__ = str.__str__


XAmzTargetUpdateSecurityConfigOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateSecurityConfig | str, open_enum_validator(XAmzTargetUpdateSecurityConfig)
]
