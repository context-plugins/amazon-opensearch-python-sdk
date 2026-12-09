from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApi(str, Enum):
    OPEN_SEARCH_SERVERLESS_BATCH_GET_LIFECYCLE_POLICY = "OpenSearchServerless.BatchGetLifecyclePolicy"

    __str__ = str.__str__


XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApi | str,
    open_enum_validator(XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApi),
]
