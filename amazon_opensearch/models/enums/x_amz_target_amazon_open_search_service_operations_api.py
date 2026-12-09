from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonOpenSearchServiceOperationsApi(str, Enum):
    OPEN_SEARCH_SERVERLESS_BATCH_GET_EFFECTIVE_LIFECYCLE_POLICY = "OpenSearchServerless.BatchGetEffectiveLifecyclePolicy"

    __str__ = str.__str__


XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonOpenSearchServiceOperationsApi | str,
    open_enum_validator(XAmzTargetAmazonOpenSearchServiceOperationsApi),
]
