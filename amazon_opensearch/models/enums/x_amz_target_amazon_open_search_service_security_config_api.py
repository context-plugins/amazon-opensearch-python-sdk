from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonOpenSearchServiceSecurityConfigApi(str, Enum):
    OPEN_SEARCH_SERVERLESS_CREATE_SECURITY_CONFIG = "OpenSearchServerless.CreateSecurityConfig"

    __str__ = str.__str__


XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonOpenSearchServiceSecurityConfigApi | str,
    open_enum_validator(XAmzTargetAmazonOpenSearchServiceSecurityConfigApi),
]
