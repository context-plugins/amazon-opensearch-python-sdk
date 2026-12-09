from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCollection(str, Enum):
    OPEN_SEARCH_SERVERLESS_UPDATE_COLLECTION = "OpenSearchServerless.UpdateCollection"

    __str__ = str.__str__


XAmzTargetUpdateCollectionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCollection | str, open_enum_validator(XAmzTargetUpdateCollection)
]
