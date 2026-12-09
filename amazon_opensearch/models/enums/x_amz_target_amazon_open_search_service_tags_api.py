from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonOpenSearchServiceTagsApi(str, Enum):
    OPEN_SEARCH_SERVERLESS_LIST_TAGS_FOR_RESOURCE = "OpenSearchServerless.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetAmazonOpenSearchServiceTagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonOpenSearchServiceTagsApi | str, open_enum_validator(XAmzTargetAmazonOpenSearchServiceTagsApi)
]
