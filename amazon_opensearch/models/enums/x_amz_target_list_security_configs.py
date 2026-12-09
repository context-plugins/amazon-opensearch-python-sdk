from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSecurityConfigs(str, Enum):
    OPEN_SEARCH_SERVERLESS_LIST_SECURITY_CONFIGS = "OpenSearchServerless.ListSecurityConfigs"

    __str__ = str.__str__


XAmzTargetListSecurityConfigsOrStr: TypeAlias = Annotated[
    XAmzTargetListSecurityConfigs | str, open_enum_validator(XAmzTargetListSecurityConfigs)
]
