from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetIngestionStream(str, Enum):
    OPEN_SEARCH_SERVERLESS_GET_INGESTION_STREAM = "OpenSearchServerless.GetIngestionStream"

    __str__ = str.__str__


XAmzTargetGetIngestionStreamOrStr: TypeAlias = Annotated[
    XAmzTargetGetIngestionStream | str, open_enum_validator(XAmzTargetGetIngestionStream)
]
