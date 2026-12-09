from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonOpenSearchServiceSecurityPolicyApi(str, Enum):
    OPEN_SEARCH_SERVERLESS_CREATE_SECURITY_POLICY = "OpenSearchServerless.CreateSecurityPolicy"

    __str__ = str.__str__


XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonOpenSearchServiceSecurityPolicyApi | str,
    open_enum_validator(XAmzTargetAmazonOpenSearchServiceSecurityPolicyApi),
]
