from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCollectionGroups(str, Enum):
    OPEN_SEARCH_SERVERLESS_LIST_COLLECTION_GROUPS = "OpenSearchServerless.ListCollectionGroups"

    __str__ = str.__str__


XAmzTargetListCollectionGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListCollectionGroups | str, open_enum_validator(XAmzTargetListCollectionGroups)
]
