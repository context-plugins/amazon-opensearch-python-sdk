from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCollections(str, Enum):
    OPEN_SEARCH_SERVERLESS_LIST_COLLECTIONS = "OpenSearchServerless.ListCollections"

    __str__ = str.__str__


XAmzTargetListCollectionsOrStr: TypeAlias = Annotated[
    XAmzTargetListCollections | str, open_enum_validator(XAmzTargetListCollections)
]
