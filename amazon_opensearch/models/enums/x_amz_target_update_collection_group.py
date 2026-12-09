from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCollectionGroup(str, Enum):
    OPEN_SEARCH_SERVERLESS_UPDATE_COLLECTION_GROUP = "OpenSearchServerless.UpdateCollectionGroup"

    __str__ = str.__str__


XAmzTargetUpdateCollectionGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCollectionGroup | str, open_enum_validator(XAmzTargetUpdateCollectionGroup)
]
