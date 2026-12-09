from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCollectionGroup(str, Enum):
    OPEN_SEARCH_SERVERLESS_CREATE_COLLECTION_GROUP = "OpenSearchServerless.CreateCollectionGroup"

    __str__ = str.__str__


XAmzTargetCreateCollectionGroupOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCollectionGroup | str, open_enum_validator(XAmzTargetCreateCollectionGroup)
]
