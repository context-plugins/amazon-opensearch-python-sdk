from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCollection(str, Enum):
    OPEN_SEARCH_SERVERLESS_DELETE_COLLECTION = "OpenSearchServerless.DeleteCollection"

    __str__ = str.__str__


XAmzTargetDeleteCollectionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCollection | str, open_enum_validator(XAmzTargetDeleteCollection)
]
