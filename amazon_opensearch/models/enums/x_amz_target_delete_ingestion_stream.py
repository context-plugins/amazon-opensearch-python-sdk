from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteIngestionStream(str, Enum):
    OPEN_SEARCH_SERVERLESS_DELETE_INGESTION_STREAM = "OpenSearchServerless.DeleteIngestionStream"

    __str__ = str.__str__


XAmzTargetDeleteIngestionStreamOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteIngestionStream | str, open_enum_validator(XAmzTargetDeleteIngestionStream)
]
