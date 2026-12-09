from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCollectionGroup(str, Enum):
    OPEN_SEARCH_SERVERLESS_DELETE_COLLECTION_GROUP = "OpenSearchServerless.DeleteCollectionGroup"

    __str__ = str.__str__


XAmzTargetDeleteCollectionGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCollectionGroup | str, open_enum_validator(XAmzTargetDeleteCollectionGroup)
]
