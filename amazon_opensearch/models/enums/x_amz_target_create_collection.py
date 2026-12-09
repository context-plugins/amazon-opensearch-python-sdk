from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCollection(str, Enum):
    OPEN_SEARCH_SERVERLESS_CREATE_COLLECTION = "OpenSearchServerless.CreateCollection"

    __str__ = str.__str__


XAmzTargetCreateCollectionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCollection | str, open_enum_validator(XAmzTargetCreateCollection)
]
