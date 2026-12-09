from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonOpenSearchServiceCollectionGroupApi(str, Enum):
    OPEN_SEARCH_SERVERLESS_BATCH_GET_COLLECTION_GROUP = "OpenSearchServerless.BatchGetCollectionGroup"

    __str__ = str.__str__


XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonOpenSearchServiceCollectionGroupApi | str,
    open_enum_validator(XAmzTargetAmazonOpenSearchServiceCollectionGroupApi),
]
