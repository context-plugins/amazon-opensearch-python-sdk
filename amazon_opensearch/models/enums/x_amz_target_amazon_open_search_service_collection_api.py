from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonOpenSearchServiceCollectionApi(str, Enum):
    OPEN_SEARCH_SERVERLESS_BATCH_GET_COLLECTION = "OpenSearchServerless.BatchGetCollection"

    __str__ = str.__str__


XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonOpenSearchServiceCollectionApi | str,
    open_enum_validator(XAmzTargetAmazonOpenSearchServiceCollectionApi),
]
