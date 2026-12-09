from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonOpenSearchServiceIndexApi(str, Enum):
    OPEN_SEARCH_SERVERLESS_CREATE_INDEX = "OpenSearchServerless.CreateIndex"

    __str__ = str.__str__


XAmzTargetAmazonOpenSearchServiceIndexApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonOpenSearchServiceIndexApi | str, open_enum_validator(XAmzTargetAmazonOpenSearchServiceIndexApi)
]
